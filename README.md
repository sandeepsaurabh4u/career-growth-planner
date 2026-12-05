# AI Career Growth Planner
A capstone MVP: upload a PDF/DOCX resume, choose a supported target role, identify evidenced skills and gaps, and generate a 30/60/90-day upskilling roadmap. Salary figures are illustrative scenarios only.

## Features
- React + TypeScript dashboard
- FastAPI backend
- PDF and DOCX text extraction (5 MB limit)
- OpenAI-powered resume profile extraction and roadmap generation when `OPENAI_API_KEY` is configured
- Transparent keyword-based demo fallback without an API key
- Curated role catalogue and deterministic skill comparison
- SQLite analysis history

## Requirements
- Python 3.11+
- Node.js 20+
- Optional OpenAI API key

## Run locally (Windows PowerShell)
1. Extract the project ZIP and open the `ai-career-growth-planner` folder in VS Code.
2. Backend:
   ```powershell
   cd backend
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```
3. Edit `backend/.env`. Add your key to `OPENAI_API_KEY=` if you have one. Keep the key private; never put it in frontend files or commit `.env`.
4. Start backend:
   ```powershell
   uvicorn app.main:app --reload --port 8000
   ```
   API docs: http://localhost:8000/docs
5. Open a second terminal:
   ```powershell
   cd frontend
   npm install
   Copy-Item .env.example .env
   npm run dev
   ```
6. Open http://localhost:5173

## Run locally (macOS/Linux)
Backend:
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and optionally add OPENAI_API_KEY
uvicorn app.main:app --reload --port 8000
```
Frontend in a second terminal:
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```
Open http://localhost:5173.

## Deploy frontend to Vercel
1. Push this project to a GitHub repository.
2. In Vercel, import the repository.
3. Set **Root Directory** to `frontend`.
4. Build command: `npm run build`; output directory: `dist`.
5. Add environment variable `VITE_API_URL` with your deployed backend URL, e.g. `https://your-api.onrender.com` (no trailing slash).
6. Deploy.

## Deploy backend to Render
1. Push the repository to GitHub.
2. Create a new **Web Service** in Render and connect the repository.
3. Select Docker runtime. Set Dockerfile path to `backend/Dockerfile` and Docker context/root directory to repository root. Alternatively create a Python web service with root directory `backend`, build command `pip install -r requirements.txt`, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
4. Add environment variables: `OPENAI_API_KEY` (optional), `OPENAI_MODEL=gpt-4o-mini`, `FRONTEND_ORIGIN=https://your-frontend.vercel.app`.
5. Deploy and copy the backend service URL into Vercel's `VITE_API_URL`, then redeploy the frontend.

**Persistence note:** SQLite is appropriate for local demonstration. For a public deployment, use a persistent disk mounted at a stable path or migrate to managed PostgreSQL; ephemeral container files can be lost on redeploy/restart. Configure a persistent disk and `DATABASE_PATH` accordingly, or replace the SQLite adapter with PostgreSQL before real multi-user use.

## API endpoints
- `GET /` health check
- `GET /api/roles` supported target roles
- `POST /api/resume/parse` multipart PDF/DOCX upload
- `POST /api/career/analyze` JSON resume text + target role + optional salary/experience
- `GET /api/career/analyses/{analysis_id}` retrieve saved analysis

## Supported starter roles
- AI Project Manager
- AI Engineer
- Solution Architect
- Senior Frontend Engineer

Add more roles and reviewed required-skill lists in `backend/app/roles.py`.

## Important limitations / responsible use
- The MVP extracts text from selectable-text PDFs; scanned image PDFs need OCR, which is not included.
- The demo fallback is keyword-based, not an LLM. Review all extracted skills.
- Resume evidence is not proof of competence; a missing keyword does not mean the candidate lacks the skill.
- Role requirements are a small illustrative catalogue, not a universal job-market standard.
- Salary output is a user-entered current salary multiplied by illustrative 10–25% scenarios. It is not live market data, a forecast, or a promise. For a stronger capstone, add sourced salary data with location, date, seniority and sample size.
- This starter does not include authentication, malware scanning, encryption-at-rest, deletion controls or production-grade privacy protections. Do not upload real sensitive resumes to a public deployment until these controls are implemented.
