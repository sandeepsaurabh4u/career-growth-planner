import json
import os
import re
from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

def _client():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    return OpenAI(api_key=key) if key else None

def extract_profile(resume_text: str) -> tuple[dict, bool]:
    client = _client()
    if client:
        try:
            response = client.chat.completions.create(
                model=MODEL,
                temperature=0.1,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": "Extract factual candidate information from the resume. Never infer a skill unless the resume supports it. Return JSON with keys candidate_name (string or null), experience_years (number or null), skills (array of strings), education (array of strings), strengths (array of strings), evidence_notes (array of strings). If unknown, use null or empty arrays."},
                    {"role": "user", "content": resume_text[:24000]}
                ]
            )
            data = json.loads(response.choices[0].message.content)
            data.setdefault("skills", []); data.setdefault("education", []); data.setdefault("strengths", [])
            data.setdefault("candidate_name", None); data.setdefault("experience_years", None)
            return data, True
        except Exception:
            pass
    # Demo fallback: keyword extraction only. This is deliberately transparent and not an LLM.
    known = ["Angular", "React", "JavaScript", "TypeScript", "Python", "FastAPI", "System Design", "Agile and Scrum", "Stakeholder Management", "Generative AI", "Prompt Engineering", "RAG", "Docker", "AWS", "Azure", "Microservices", "Node.js", "SQL", "PostgreSQL", "Machine Learning", "LLM concepts", "Team Leadership", "Frontend Architecture", "API Design", "CI/CD", "Web Performance"]
    lower = resume_text.lower()
    skills = [s for s in known if s.lower() in lower]
    exp = re.search(r"(\d{1,2})\s*\+?\s*years?", lower)
    return {"candidate_name": None, "experience_years": float(exp.group(1)) if exp else None, "skills": skills, "education": [], "strengths": [], "evidence_notes": ["Demo mode uses keyword matching; verify extracted skills manually."]}, False

def generate_roadmap(role: str, gaps: list[dict], profile: dict) -> tuple[list[dict], bool]:
    client = _client()
    if client:
        try:
            response = client.chat.completions.create(
                model=MODEL, temperature=0.3, response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": "Create a practical learning roadmap. Return JSON with a roadmap array of exactly three objects. Each object must have period, objective, topics (array), activities (array), deliverable, estimated_hours. Keep recommendations realistic and do not promise employment or salary outcomes."},
                    {"role": "user", "content": json.dumps({"target_role": role, "skill_gaps": gaps, "candidate_skills": profile.get("skills", [])})}
                ]
            )
            data = json.loads(response.choices[0].message.content)
            if isinstance(data.get("roadmap"), list) and len(data["roadmap"]) >= 3:
                return data["roadmap"][:3], True
        except Exception:
            pass
    priorities = [g["name"] for g in gaps]
    chunks = [priorities[:3], priorities[3:6], priorities[6:9]]
    periods = ["Days 1–30", "Days 31–60", "Days 61–90"]
    activities = [
        ["Complete introductory learning modules", "Take notes and complete short exercises", "Explain key concepts in your own words"],
        ["Build a guided hands-on project", "Apply the skills to a realistic use case", "Publish project documentation"],
        ["Build an end-to-end portfolio project", "Test and refine the solution", "Prepare a short project demonstration"]
    ]
    roadmap = []
    for i, period in enumerate(periods):
        topics = chunks[i] or ["Consolidate existing skills", "Review target-role expectations"]
        roadmap.append({"period": period, "objective": f"Develop practical capability in {', '.join(topics[:2])}", "topics": topics, "activities": activities[i], "deliverable": ["Learning notes and skill exercises", "Working mini-project", "Portfolio-ready capstone project"][i], "estimated_hours": [15, 25, 35][i]})
    return roadmap, False
