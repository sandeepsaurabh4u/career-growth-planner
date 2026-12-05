import json
import os
import re
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import fitz
from docx import Document
from io import BytesIO
from .database import init_db, get_connection
from .schemas import AnalysisRequest, AnalysisResponse
from .roles import ROLE_CATALOG, ALIASES, ROLE_ALIASES
from .ai_service import extract_profile, generate_roadmap

load_dotenv()
app = FastAPI(title="AI Career Growth Planner API", version="1.0.0", description="Resume-based skill gap and career roadmap MVP")
origins = [x.strip() for x in os.getenv("FRONTEND_ORIGIN", "http://localhost:5173").split(",")]
app.add_middleware(CORSMiddleware, allow_origins=origins + ["http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup(): init_db()

@app.get("/")
def root(): return {"message": "AI Career Growth Planner API", "docs": "/docs", "status": "healthy"}

@app.get("/api/roles")
def get_roles(): return {"roles": list(ROLE_CATALOG.keys())}

@app.post("/api/resume/parse")
async def parse_resume(file: UploadFile = File(...)):
    filename = (file.filename or "").lower()
    raw = await file.read()
    if len(raw) > 5 * 1024 * 1024: raise HTTPException(413, "File exceeds 5 MB limit")
    try:
        if filename.endswith(".pdf"):
            doc = fitz.open(stream=raw, filetype="pdf")
            text = "\n".join(page.get_text() for page in doc)
        elif filename.endswith(".docx"):
            doc = Document(BytesIO(raw))
            text = "\n".join(p.text for p in doc.paragraphs)
            for table in doc.tables:
                text += "\n" + "\n".join(" | ".join(cell.text for cell in row.cells) for row in table.rows)
        else: raise HTTPException(400, "Please upload a PDF or DOCX file")
    except HTTPException: raise
    except Exception: raise HTTPException(400, "Could not read this document. Try another PDF or DOCX.")
    text = text.strip()
    if len(text) < 30: raise HTTPException(400, "Not enough selectable text found. Scanned image-only PDFs are not supported in this MVP.")
    return {"filename": file.filename, "resume_text": text[:50000], "characters": len(text)}

def normalise_skill(skill: str) -> str:
    s = re.sub(r"\s+", " ", skill.strip().lower())
    return ALIASES.get(s, s)

@app.post("/api/career/analyze", response_model=AnalysisResponse)
def analyze(req: AnalysisRequest):
    role = ROLE_ALIASES.get(req.target_role.strip().lower(), req.target_role.strip())
    role_data = ROLE_CATALOG.get(role)
    if not role_data:
        # Keep MVP deterministic: unsupported roles require adding a reviewed role profile.
        raise HTTPException(400, f"Role not yet in the MVP catalogue. Supported roles: {', '.join(ROLE_CATALOG.keys())}")
    profile, ai_used = extract_profile(req.resume_text)
    candidate_skills = profile.get("skills", [])
    candidate_set = {normalise_skill(s) for s in candidate_skills}
    matched, partial, missing = [], [], []
    for item in role_data["skills"]:
        name = item["name"]
        key = normalise_skill(name)
        found = key in candidate_set or any(key in s or s in key for s in candidate_set if len(s) > 3)
        result = {**item, "evidence": "Mentioned in resume" if found else "No explicit evidence found"}
        if found: matched.append(result)
        else: missing.append(result)
    total = len(role_data["skills"])
    score = round((len(matched) + 0.35 * len(partial)) / total * 100) if total else 0
    roadmap, roadmap_ai = generate_roadmap(role, missing, profile)
    # Salary output is intentionally a user-entered scenario, not an asserted market benchmark.
    current = req.current_salary_lpa
    salary = {"currency": req.currency, "current_lpa": current, "illustrative_target_low_lpa": round(current * 1.10, 2) if current is not None else None, "illustrative_target_high_lpa": round(current * 1.25, 2) if current is not None else None, "note": "Illustrative 10–25% scenario only, not a market salary benchmark or guaranteed uplift. Validate against current role-, location- and company-specific salary data."}
    summary = f"Your resume shows explicit evidence for {len(matched)} of {total} skills in the {role} starter profile. Focus first on high-priority gaps, then validate the roadmap against real job descriptions."
    result = {"candidate_profile": profile, "target_role": role, "match_score": score, "matched_skills": matched, "partial_skills": partial, "missing_skills": missing, "roadmap": roadmap, "salary_estimate": salary, "summary": summary, "ai_powered": ai_used or roadmap_ai}
    with get_connection() as conn:
        cur = conn.execute("INSERT INTO analyses (target_role,candidate_name,experience_years,current_salary,currency,resume_text,result_json) VALUES (?,?,?,?,?,?,?)", (role, profile.get("candidate_name"), req.experience_years or profile.get("experience_years"), current, req.currency, req.resume_text[:50000], json.dumps(result)))
        result["analysis_id"] = cur.lastrowid
    return result

@app.get("/api/career/analyses/{analysis_id}")
def get_analysis(analysis_id: int):
    with get_connection() as conn:
        row = conn.execute("SELECT result_json, created_at FROM analyses WHERE id=?", (analysis_id,)).fetchone()
    if not row: raise HTTPException(404, "Analysis not found")
    data = json.loads(row["result_json"]); data["created_at"] = row["created_at"]; data["analysis_id"] = analysis_id
    return data
