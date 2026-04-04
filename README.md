```markdown
# 🔗 GitHub Cloud Connector

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub_API-v3-181717?style=for-the-badge&logo=github&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> A **production-ready REST API** built with **Python + FastAPI** that integrates with GitHub's REST API v3.  
> Demonstrates secure token authentication, real API integration, modular code structure, and comprehensive error handling.

[ Quick Start](#-quick-start) • [📖 API Docs](#-api-endpoints) • [Architecture](#-architecture) • [ Testing](#-testing-the-api)

</div>

---

##  What is This Project?

**GitHub Cloud Connector** is a backend REST API that acts as a secure middleware between your application and GitHub's official REST API v3.

```
┌─────────────┐      ┌─────────────────────┐      ┌─────────────────┐
│   You/App   │ ───► │  GitHub Connector   │ ───► │  GitHub API v3  │
│  (Client)   │ ◄─── │  (FastAPI Backend)  │ ◄─── │ (api.github.com)│
└─────────────┘      └─────────────────────┘      └─────────────────┘
```

### Real World Use Cases
- A dashboard that displays your GitHub repositories
- A tool that automatically creates issues
- A system that tracks commits in real time

---

## Features

| Feature | Description |
|---------|-------------|
|  **Authentication** | Secure GitHub Personal Access Token (PAT) via `.env` file |
|  **Fetch Repositories** | Get all public repositories for any GitHub user |
|  **List Issues** | View issues filtered by `open`, `closed`, or `all` |
|  **Create Issues** | Create new issues with title, body, and labels |
|  **Fetch Commits** | Get recent commits (configurable limit 1–100) |
|  **User Profile** | Get authenticated user's GitHub profile details |
|  **Error Handling** | Handles API failures, invalid inputs, network errors |
|  **API Docs** | Auto-generated Swagger UI and ReDoc documentation |
|  **Input Validation** | Automatic request validation using Pydantic models |
|  **Logging** | Structured logging for every request and response |

---

##  Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Core programming language |
| **FastAPI** | 0.109.0 | Modern REST API framework with auto-generated docs |
| **Uvicorn** | 0.27.0 | Lightning-fast ASGI server |
| **Requests** | 2.31.0 | HTTP client to communicate with GitHub API |
| **Pydantic** | 2.5.3 | Data validation and request/response schemas |
| **Pydantic-Settings** | 2.1.0 | Load and validate environment variables |
| **Python-dotenv** | 1.0.0 | Read `.env` file into environment |

---

##  Architecture

###  Project Structure

```
github-connector/
│
├── 📄 .env                  # Secret tokens (NEVER commit this!)
├── 📄 .env.example          # Template showing required variables
├── 📄 .gitignore            # Ignores .env and venv folder
│
├── 🐍 config.py             # Reads .env and exposes app settings
├── 🐍 github_client.py      # All GitHub API communication logic
├── 🐍 models.py             # Request/response data shapes (Pydantic)
├── 🐍 main.py               # FastAPI app — all routes and endpoints
│
├── 📄 requirements.txt      # All Python dependencies
└── 📄 README.md             # Project documentation
```

###  Structure Visualization

```
                ┌─────────────────┐
                │    main.py      │  ◄── Entry Point (FastAPI App)
                │   (Routes)      │
                └────────┬────────┘
                         │
          ┌──────────────┼──────────────┐
          │              │              │
          ▼              ▼              ▼
  ┌───────────┐  ┌─────────────┐  ┌──────────┐
  │ models.py │  │github_client│  │config.py │
  │ (Schemas) │  │   (API)     │  │(Settings)│
  └───────────┘  └──────┬──────┘  └────┬─────┘
                        │              │
                        │              ▼
                        │         ┌─────────┐
                        │         │  .env   │
                        │         │(Secrets)│
                        │         └─────────┘
                        ▼
                ┌───────────────┐
                │  GitHub API   │
                │(api.github.com)│
                └───────────────┘
```

---

###  Complete Request Flow

```
┌──────────────────────────────────────────────────────────────────────┐
│                            REQUEST FLOW                              │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   User/Client                                                      │
│      │                                                               │
│      │  1) HTTP Request (e.g., GET /repos/username)                  │
│      ▼                                                               │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │   main.py — Receives request, validates input, logs it     │    │
│  └──────────────────────────────────────────────────────────────┘    │
│      │                                                               │
│      │  2) Calls GitHubClient method                                │
│      ▼                                                               │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │   github_client.py — Builds URL, adds auth headers         │    │
│  └──────────────────────────────────────────────────────────────┘    │
│      │                                                               │
│      │  3) HTTP Request with Authorization Header                   │
│      ▼                                                               │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │   GitHub REST API v3 — Validates token, returns JSON       │    │
│  └──────────────────────────────────────────────────────────────┘    │
│      │                                                               │
│      │  4) Raw JSON Response                                        │
│      ▼                                                               │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │   github_client.py — Filters & returns clean data          │    │
│  └──────────────────────────────────────────────────────────────┘    │
│      │                                                               │
│      │  5) Clean JSON Response                                      │
│      ▼                                                               │
│  ┌──────────────────────────────────────────────────────────────┐    │
│  │   main.py — Wraps response in standard format              │    │
│  └──────────────────────────────────────────────────────────────┘    │
│      │                                                               │
│      │  6) Final Response                                           │
│      ▼                                                               │
│   Client receives clean JSON data ✅                               │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

##  File Breakdown

<details>
<summary>1️ <b>.env</b> — Secret Configuration File</summary>

```
PURPOSE:
  Stores your GitHub Personal Access Token and username.
  This file is NEVER committed to GitHub.

WHY SEPARATE FILE?
  • Security  : Secrets not hardcoded in code
  • Flexibility: Different tokens for dev/prod environments
  • Safety    : Listed in .gitignore, never pushed to GitHub
```
</details>

<details>
<summary>2️ <b>config.py</b> — Settings Manager</summary>

```
PURPOSE:
  Reads the .env file and makes all settings available to the app.

KEY CONCEPTS:
  • Uses pydantic-settings BaseSettings to auto-read .env
  • Uses @lru_cache so .env is only read ONCE (efficient)
  • validate_token() checks token is set before app starts
  • If token is missing → app refuses to start immediately

WHY SEPARATE FILE?
  • All settings in ONE place
  • Easy to find and change
  • Other files just import settings — they don't read .env directly
```
</details>

<details>
<summary>3️ <b>github_client.py</b> — GitHub API Engine</summary>

```
PURPOSE:
  Handles ALL communication with GitHub's REST API.
  No other file talks to GitHub directly.

METHODS:
  ┌─────────────────────────────┬───────────────────────────────────┐
  │ Method                      │ GitHub API Endpoint               │
  ├─────────────────────────────┼───────────────────────────────────┤
  │ get_authenticated_user()    │ GET /user                         │
  │ get_user_repos(username)    │ GET /users/{username}/repos       │
  │ list_issues(owner, repo)    │ GET /repos/{owner}/{repo}/issues  │
  │ create_issue(...)           │ POST /repos/{owner}/{repo}/issues │
  │ get_commits(owner, repo)    │ GET /repos/{owner}/{repo}/commits │
  └─────────────────────────────┴───────────────────────────────────┘

WHY SEPARATE FILE?
  • GitHub logic is completely isolated
  • If GitHub changes their API, only this file needs updating
  • main.py stays clean and focused on routing only
```
</details>

<details>
<summary>4️ <b>models.py</b> — Data Shapes</summary>

```
PURPOSE:
  Defines exactly what data the API accepts and returns.
  Pydantic automatically validates all incoming requests.

KEY MODELS:
  CreateIssueRequest → Validates POST /create-issue body
    • owner  : required string
    • repo   : required string
    • title  : required string (min 1 character)
    • body   : optional string
    • labels : optional list of strings

WHY SEPARATE FILE?
  • Models are reusable across the app
  • Keeps main.py clean
  • Single source of truth for data shapes
```
</details>

<details>
<summary>5️ <b>main.py</b> — API Entry Point</summary>

```
PURPOSE:
  The entry point of the application.
  Defines all API routes and handles HTTP requests/responses.

ENDPOINTS:
  ┌────────┬──────────────────────────────┬────────────────────────┐
  │ Method │ Endpoint                     │ Description            │
  ├────────┼──────────────────────────────┼────────────────────────┤
  │ GET    │ /                            │ Root info              │
  │ GET    │ /health                      │ Health check           │
  │ GET    │ /user                        │ Authenticated profile  │
  │ GET    │ /repos/{username}            │ User repositories      │
  │ GET    │ /issues/{owner}/{repo}       │ List issues            │
  │ POST   │ /create-issue                │ Create new issue       │
  │ GET    │ /commits/{owner}/{repo}      │ Recent commits         │
  └────────┴──────────────────────────────┴────────────────────────┘
```
</details>

---

##  Quick Start

### Step 1: Get Your GitHub Personal Access Token

```
┌─────────────────────────────────────────────────────────────────────┐
│               HOW TO GET GITHUB PERSONAL ACCESS TOKEN             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. Log in to GitHub.com                                            │
│  2. Click your profile picture → Settings                           │
│  3. Scroll down → Developer Settings (left sidebar)                 │
│  4. Personal Access Tokens → Tokens (classic)                       │
│  5. Generate new token (classic)                                    │
│  6. Fill in:                                                        │
│       • Note       : github-connector                               │
│       • Expiration : 90 days (recommended)                          │
│  7. Select scopes:                                                  │
│        repo       → Read/write repos and create issues            │
│        user       → Read your GitHub profile                      │
│        user:email → Read your email address                       │
│  8. Click "Generate token"                                          │
│  9. COPY THE TOKEN NOW — GitHub shows it only ONCE!             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/AbdulKarishma/github-connector.git
cd github-connector
```

### Step 3: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — Mac/Linux
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment

```bash
cp .env.example .env
```

Open `.env` and add your token:

```env
GITHUB_TOKEN=ghp_paste_your_token_here
GITHUB_API_BASE_URL=https://api.github.com
```

### Step 6: Run the Server

```bash
python main.py
```

**Expected Output:**

```
2025-04-03 12:00:00 | INFO | Starting GitHub Cloud Connector API...
2025-04-03 12:00:00 | INFO | GitHub API Base URL : https://api.github.com
2025-04-03 12:00:00 | INFO | GitHub Token        : Configured ✓
2025-04-03 12:00:00 | INFO | API Docs            : http://127.0.0.1:8000/docs
2025-04-03 12:00:00 | INFO | API is ready to accept requests!
INFO: Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

---

##  Testing the API

### Option 1: Swagger UI  (Recommended)

```
1. Start the server  → python main.py
2. Open browser      → http://127.0.0.1:8000/docs
3. Click any endpoint
4. Click "Try it out"
5. Fill in parameters
6. Click "Execute"
7. See live response 
```

```
┌─────────────────────────────────────────────────────────────────────┐
│                      SWAGGER UI INTERFACE                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  GitHub Cloud Connector API                                         │
│  ──────────────────────────                                         │
│                                                                     │
│  ▼ General                                                          │
│    ├── GET  /          API overview                                 │
│    └── GET  /health    Health check                                 │
│                                                                     │
│  ▼ User                                                             │
│    └── GET  /user      Get authenticated user profile               │
│                                                                     │
│  ▼ Repositories                                                     │
│    └── GET  /repos/{username}        Get all user repos             │
│                                                                     │
│  ▼ Issues                                                           │
│    ├── GET  /issues/{owner}/{repo}   List issues                    │
│    └── POST /create-issue            Create a new issue             │
│                                                                     │
│  ▼ Commits                                                          │
│    └── GET  /commits/{owner}/{repo}  Get recent commits             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Option 2: ReDoc

```
Open browser → http://127.0.0.1:8000/redoc
```

---

##  API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API overview and info |
| `GET` | `/health` | Health check |
| `GET` | `/user` | Get authenticated user profile |
| `GET` | `/repos/{username}` | Get all repositories for a user |
| `GET` | `/issues/{owner}/{repo}` | List issues (filter by state) |
| `POST` | `/create-issue` | Create a new issue |
| `GET` | `/commits/{owner}/{repo}` | Get recent commits |

---

##  Security

-  Token stored in `.env` file — never hardcoded
-  `.env` listed in `.gitignore` — never pushed to GitHub
-  `.env.example` provided as a safe template
-  Token validated at startup — app won't run without it

---

##  Author

**Abdul Karishma**  
[![GitHub](https://img.shields.io/badge/GitHub-AbdulKarishma-181717?style=flat&logo=github)](https://github.com/AbdulKarishma)

---

##  License

This project is licensed under the **MIT License**.

---

<div align="center">
  <b> If you found this project helpful, please give it a star!</b>
</div>
```