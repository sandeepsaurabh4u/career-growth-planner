# AI Career Growth Planner

A resume-based career planning application that helps a user compare
their current skills with a target role, identify skill gaps, and create
a personalised upskilling roadmap.

This guide explains how to set up and run the application locally on
**Windows 11**.

## 1. Technology stack

-   **Frontend:** React, TypeScript, Vite and Tailwind CSS
-   **Backend:** Python, FastAPI and Uvicorn
-   **Resume parsing:** PyMuPDF for PDF files and python-docx for DOCX
    files
-   **AI integration:** OpenAI API (used by the backend)
-   **API documentation:** FastAPI Swagger UI

> The backend has been confirmed to start successfully in the
> development environment at `http://127.0.0.1:8000`.

## 2. Prerequisites

Install the following:

1.  Windows 11
2.  Python 3.14 (the current development setup uses Python 3.14.4)
3.  Node.js LTS and npm
4.  Git (optional, if cloning the project)
5.  An OpenAI API key if you want to use AI-powered career analysis

Check the installed versions in Command Prompt:

``` cmd
py --version
node --version
npm --version
```

If `node` or `npm` is not recognised, install the current Node.js LTS
release from <https://nodejs.org/> and open a new terminal.

## 3. Project structure

The project is expected to have a structure similar to the following:

``` text
ai-career-growth-planner/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── ai_service.py
│   │   ├── database.py
│   │   ├── roles.py
│   │   └── schemas.py
│   ├── requirements.txt
│   ├── .env
│   └── .venv/                 # Created locally; do not commit
│
└── frontend/
    ├── package.json
    ├── src/
    └── ...
```

Some files may differ depending on the version of the source code you
have. Use the actual `package.json`, `requirements.txt`, and
`.env.example` supplied with your project as the source of truth.

## 4. Backend setup (FastAPI)

### Step 4.1 - Open Command Prompt

Go to the backend folder. Update the path if you stored the project
elsewhere:

``` cmd
cd /d D:\dev\ai-career-growth-planner\backend
```

### Step 4.2 - Create a virtual environment

Use the Python launcher to create a virtual environment with Python
3.14:

``` cmd
py -3.14 -m venv .venv
```

Python 3.14 can remain installed system-wide. The virtual environment
keeps this project's Python packages separate from other projects.

### Step 4.3 - Activate the virtual environment

For Command Prompt (CMD):

``` cmd
.venv\Scripts\activate
```

For PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

After activation, the terminal prompt should begin with `(.venv)`.

If PowerShell blocks activation because of its execution policy, use
Command Prompt instead. You do not need to change the machine-wide
execution policy just for this project.

### Step 4.4 - Upgrade pip and install packages

``` cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Use the project's current `requirements.txt`. Do not mix global Python
packages with the virtual environment.

### Step 4.5 - Configure environment variables

Check whether the backend contains `.env.example` or another
environment-variable template. If it does, copy it to `.env`:

``` cmd
copy .env.example .env
```

Open `.env` and fill in the values requested by the template. For an
OpenAI-powered setup, this normally includes an API key, for example:

``` env
OPENAI_API_KEY=your_openai_api_key
```

Use the exact variable names expected by `backend/app/ai_service.py` or
the supplied `.env.example`; do not add guessed variable names if the
code uses different names.

**Security:** Keep `.env` private. Do not commit it to Git, put the API
key in the React frontend, or share it in screenshots. The API key must
be read by the backend only.

If the application supports non-AI endpoints without an API key, those
endpoints can still be tested; AI analysis will require valid provider
configuration.

### Step 4.6 - Start the backend

From the `backend` folder, with `(.venv)` active:

``` cmd
uvicorn app.main:app --reload
```

The backend should be available at:

-   API base URL: `http://127.0.0.1:8000`
-   Interactive Swagger documentation: `http://127.0.0.1:8000/docs`
-   OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

Keep this terminal open while using the application. To stop the
backend, press `Ctrl+C`.

## 5. Test the backend APIs

Open `http://127.0.0.1:8000/docs` in a browser.

The current API documentation shows these endpoints:

  --------------------------------------------------------------------------------------
  Method                  Endpoint                               Purpose
  ----------------------- -------------------------------------- -----------------------
  GET                     `/`                                    Root/health response

  GET                     `/api/roles`                           Get available target
                                                                 roles

  POST                    `/api/resume/parse`                    Upload and parse a
                                                                 resume

  POST                    `/api/career/analyze`                  Run career analysis

  GET                     `/api/career/analyses/{analysis_id}`   Retrieve a saved
                                                                 analysis
  --------------------------------------------------------------------------------------

To test an endpoint:

1.  Expand the endpoint row in Swagger UI.
2.  Select **Try it out**.
3.  Enter the required parameters or upload a sample PDF/DOCX resume.
4.  Select **Execute**.
5.  Review the response body and HTTP status code.

Start with `GET /api/roles`. It should return a successful response
(normally HTTP `200`) when the backend is running.

For the resume and analysis endpoints, follow the request schema
displayed by Swagger UI. The schema shown by the running application is
authoritative if it differs from an example or older document.

## 6. Frontend setup (React)

Open a **second** Command Prompt window. Leave the backend running in
the first window.

Go to the frontend folder:

``` cmd
cd /d D:\dev\ai-career-growth-planner\frontend
```

Install the dependencies declared by the frontend project:

``` cmd
npm install
```

Start the Vite development server:

``` cmd
npm run dev
```

Vite prints the local URL in the terminal. Open the exact URL it
displays; the usual default is:

`http://localhost:5173`

If `npm run dev` reports a missing script, open `frontend/package.json`
and check the available scripts. Use the script defined there rather
than adding a new one blindly.

## 7. Connect the frontend to the backend

The React application must send API requests to the backend base URL:

`http://127.0.0.1:8000`

Check the frontend's environment template and API service/configuration
files for the expected variable name. If the project uses a Vite
environment variable, it commonly has a name such as:

``` env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Only use this example if the frontend code actually reads
`VITE_API_BASE_URL`. Vite exposes variables prefixed with `VITE_` to
browser code, so never put secrets or the OpenAI API key in a `VITE_`
variable.

If the browser console reports a CORS error, check the backend CORS
configuration in `backend/app/main.py` and ensure it allows the exact
frontend origin printed by Vite (for example, `http://localhost:5173`).
Do not solve CORS by allowing every origin in a production deployment.

## 8. Run the complete application

For local development, use two terminals:

**Terminal 1 - Backend**

``` cmd
cd /d D:\dev\ai-career-growth-planner\backend
.venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend**

``` cmd
cd /d D:\dev\ai-career-growth-planner\frontend
npm run dev
```

Open the frontend URL printed by Vite. The expected user journey is:

1.  Open the Career Growth Planner in the browser.
2.  Upload a resume in a supported format (PDF or DOCX, as implemented
    by the backend).
3.  Select or enter the target role.
4.  Submit the analysis request.
5.  Review the skill comparison and identified gaps.
6.  Review the generated upskilling roadmap, if AI analysis is
    configured.

The exact fields and screens depend on the frontend version in your
source folder.

## 9. Common problems and solutions

### `py -3.14` is not recognised

Run:

``` cmd
py --list
```

Confirm that Python 3.14 is listed. If it is not, repair the Python
installation or use the full path to the intended Python executable.

### `pydantic-core` build fails or reports `link.exe` not found

This indicates pip is trying to compile a native extension and cannot
find the Microsoft C++ linker. First activate the project's virtual
environment and update pip:

``` cmd
python -m pip install --upgrade pip
```

Then check whether a compatible prebuilt wheel is available:

``` cmd
python -m pip install --only-binary=:all: "pydantic-core>=2.33.2"
```

Use compatible Pydantic and Pydantic Core versions together. Do not
force-install a Core version that conflicts with the Pydantic version
pinned in `requirements.txt`. If installation still fails, review the
Python version, package pins, and pip error before changing
dependencies.

### `ModuleNotFoundError: No module named 'app'`

Make sure the current directory is the `backend` folder and that
`backend/app/main.py` exists. Start the server from the backend folder
using:

``` cmd
uvicorn app.main:app --reload
```

### `Address already in use` / port 8000 is busy

Another process is using port 8000. Stop the other server with `Ctrl+C`,
or start this instance on another port:

``` cmd
uvicorn app.main:app --reload --port 8001
```

If you change the backend port, update the frontend API base URL
accordingly.

### Frontend cannot connect to backend

-   Confirm the backend is running.
-   Open `http://127.0.0.1:8000/docs` and verify it loads.
-   Confirm the frontend API base URL points to the backend.
-   Check browser Developer Tools (F12), especially Console and Network.
-   Check the backend terminal for errors and CORS configuration.

### OpenAI authentication or quota error

Confirm that the backend `.env` contains the correct API key variable
and value expected by the code. Check that the key is active and that
the API account has the required billing/usage access. Restart the
backend after changing `.env`.

### Resume parsing returns empty text

Try a text-based PDF or DOCX file. A scanned/image-only PDF may require
OCR, which may not be included in this MVP. Do not assume OCR is
available unless it has been implemented.

## 10. Development notes and security

-   Keep the OpenAI API key on the backend only.
-   Do not commit `.env`, `.venv`, `node_modules`, uploaded resumes, or
    local database files containing personal information.
-   Add appropriate entries to `.gitignore`.
-   Treat resume contents as untrusted user input.
-   Validate file type and size on the backend.
-   Use HTTPS, secure secret storage, and a production database before
    public deployment.
-   The local development server (`--reload`) is for development, not
    production.
-   Career-fit scores and salary estimates should be presented as
    guidance, not guarantees.

## 11. Quick start checklist

-   [ ] Python 3.14 is available (`py --list`).
-   [ ] Node.js and npm are available (`node --version`,
    `npm --version`).
-   [ ] Backend virtual environment created and activated.
-   [ ] Backend dependencies installed from `requirements.txt`.
-   [ ] Backend `.env` configured if AI analysis is required.
-   [ ] FastAPI starts with `uvicorn app.main:app --reload`.
-   [ ] Swagger UI opens at `http://127.0.0.1:8000/docs`.
-   [ ] Frontend dependencies installed with `npm install`.
-   [ ] Frontend starts with `npm run dev`.
-   [ ] Frontend can reach the backend API.

------------------------------------------------------------------------

**Project:** AI Career Growth Planner\
**Purpose:** Resume-based skill-gap analysis and personalised career
development roadmap\
**Local development environment:** Windows 11, Python 3.14, FastAPI,
React and Vite
