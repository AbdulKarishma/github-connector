# 🔗 GitHub Cloud Connector

> A production-ready REST API built with **Python + FastAPI** that integrates with GitHub's REST API v3.
> This project demonstrates secure token authentication, real API integration, modular code structure, and comprehensive error handling.

##  What is This Project?

**GitHub Cloud Connector** is a backend REST API that connects your application to GitHub's official REST API v3.

Think of it as a **middleman** — instead of calling GitHub API directly, you call this connector, and it handles everything for you.

┌─────────────┐      ┌─────────────────────┐      ┌─────────────────┐
│   You/App   │ ───► │ GitHub Connector    │ ───► │ GitHub API v3   │
│  (Client)   │ ◄─── │ (FastAPI Backend)   │ ◄─── │(api.github.com) │
└─────────────┘      └─────────────────────┘      └─────────────────┘

**Real World Use Cases:**
- A dashboard that shows your GitHub repositories
- A tool that automatically creates issues
- A system that tracks commits in real time

---

##  How It Works

### Complete Request Flow Diagram
┌──────────────────────────────────────────────────────────────────────┐
│                            REQUEST FLOW                              │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  📱 User/Client                                                      │
│      │                                                               │
│      │  1) HTTP Request (e.g., GET /repos/username)                  │
│      ▼                                                               │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │  📄 main.py (FastAPI Routes)                                   │  │
│  │  • Receives HTTP request                                       │  │
│  │  • Validates input parameters                                  │  │
│  │  • Logs the request                                            │  │
│  └────────────────────────────────────────────────────────────────┘  │
│      │                                                               │
│      │  2) Calls GitHubClient method                                │
│      ▼                                                               │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │  🐍 github_client.py (GitHub API Logic)                        │  │
│  │  • Builds the GitHub API URL                                   │  │
│  │  • Adds authentication headers (token)                         │  │
│  │  • Sends request to GitHub                                     │  │
│  └────────────────────────────────────────────────────────────────┘  │
│      │                                                               │
│      │  3) HTTP Request with Authorization Header                   │
│      ▼                                                               │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │  🌐 GitHub REST API v3 (https://api.github.com)                │  │
│  │  • Validates token                                             │  │
│  │  • Processes request                                           │  │
│  │  • Returns raw JSON data                                       │  │
│  └────────────────────────────────────────────────────────────────┘  │
│      │                                                               │
│      │  4) Raw JSON Response (lots of data)                         │
│      ▼                                                               │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │  🐍 github_client.py                                             │
│  │  • Filters only needed fields                                  │  │
│  │  • Returns clean, simple data                                  │  │
│  └────────────────────────────────────────────────────────────────┘  │
│      │                                                               │
│      │  5) Clean JSON Response                                      │
│      ▼                                                               │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │  📄 main.py                                                     │  │
│  │  • Wraps response in standard format                           │  │
│  │  • Returns to client                                           │  │
│  └────────────────────────────────────────────────────────────────┘  │
│      │                                                               │
│      │  6) Final Response                                           │
│      ▼                                                               │
│  📱 User/Client receives clean JSON data ✅                         │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘

## ✅ Features


Feature                | Description
-----------------------|-----------------------------------------------
Authentication         | Secure GitHub Personal Access Token (PAT) via .env file
Fetch Repositories     | Get all public repositories for any GitHub user
List Issues            | View issues filtered by open, closed, or all
Create Issues          | Create new issues with title, body, and labels
Fetch Commits          | Get recent commits (configurable limit 1-100)
User Profile           | Get authenticated user's GitHub profile details
Error Handling         | Handles API failures, invalid inputs, network errors
API Docs               | Auto-generated Swagger UI and ReDoc documentation
Input Validation       | Automatic request validation using Pydantic models
Logging                | Structured logging for every request and response



## 🛠️ Tech Stack

| Technology | Version | Why We Used It |
|------------|---------|----------------|
| **Python** | 3.8+ | Programming language |
| **FastAPI** | 0.109.0 | Fast modern REST API framework with auto-generated docs |
| **Uvicorn** | 0.27.0 | Lightning fast ASGI server to run FastAPI |
| **Requests** | 2.31.0 | Simple HTTP library to call GitHub API |
| **Pydantic** | 2.5.3 | Data validation and request/response schemas |
| **Pydantic-Settings** | 2.1.0 | Load and validate environment variables from `.env` |
| **Python-dotenv** | 1.0.0 | Read `.env` file into environment variables |

---

##  Project Structure
github-connector/
│
├── 📄 .env # Your secret tokens (NEVER commit this!)
├── 📄 .env.example # Template showing what variables are needed
├── 📄 .gitignore # Tells Git to ignore .env and venv folder
│
├── 🐍 config.py # Reads .env file and makes settings available
├── 🐍 github_client.py # All GitHub API communication logic
├── 🐍 models.py # Request and response data shapes (Pydantic)
├── 🐍 main.py # FastAPI app with all routes and endpoints
│
├── 📄 requirements.txt # All Python packages needed
└── 📄 README.md # This documentation file
### Structure Visualization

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


### 1️ `.env` — Secret Configuration File
PURPOSE:
Stores your GitHub Personal Access Token and username.
This file is NEVER committed to GitHub because it contains sensitive data.

WHY SEPARATE FILE?
• Security: Secrets not hardcoded in code
• Flexibility: Different tokens for dev/prod environments
• Safety: Listed in .gitignore, never pushed to GitHub

---

### 2️⃣ `config.py` — Settings Manager

``` python
# What this file does:
# 1. Reads the .env file automatically
# 2. Makes all settings available to the whole app
# 3. Validates that required settings exist
# 4. Caches settings so .env is read only ONCE

PURPOSE:
   Reads the .env file and makes all settings available to the application.

KEY CONCEPTS:
   • Uses pydantic-settings BaseSettings to auto-read .env
   • Uses @lru_cache so .env is only read ONCE (efficient)
   • validate_token() checks token is set before app starts
   • If token is missing → app refuses to start immediately

WHY SEPARATE FILE?
   • All settings in ONE place
   • Easy to find and change
   • Other files just import settings — they don't read .env directly

3️⃣ github_client.py — GitHub API Engine

# What this file does:
# 1. Contains GitHubClient class with all GitHub operations
# 2. __init__() sets up authentication headers ONCE
# 3. _make_request() is the core function - all methods use it
# 4. Each public method calls _make_request() and returns clean data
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
   • Easy to add new GitHub endpoints late

4️⃣ models.py — Data Shapes
# What this file does:
# 1. Defines exactly what data the API accepts
# 2. Defines exactly what data the API returns
# 3. Pydantic automatically validates all incoming requests

PURPOSE:
   Defines exactly what data the API accepts and returns.
   Pydantic automatically validates all incoming requests.

KEY MODELS:
   CreateIssueRequest → Validates POST /create-issue body
     • owner: required string
     • repo: required string  
     • title: required string (min 1 character)
     • body: optional string
     • labels: optional list of strings

WHY SEPARATE FILE?
   • Models are reusable across the app
   • Keeps main.py clean
   • Easy to add new models later
   • Single source of truth for data shapes

5️⃣ main.py — API Server (Entry Point)
# What this file does:
# 1. Creates the FastAPI application
# 2. Defines all API routes/endpoints
# 3. Handles HTTP requests and responses
# 4. Manages app startup and shutdown

PURPOSE:
   The entry point of the application.
   Defines all API routes and handles HTTP requests/responses.

KEY CONCEPTS:
   • FastAPI app with lifespan (startup + shutdown events)
   • Startup: validates token, logs that app is ready
   • Each endpoint calls github_client methods
   • All endpoints wrapped in try/except for error handling
   • Logging on every request for debugging

ENDPOINTS DEFINED HERE:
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

WHY SEPARATE FILE?
   • Only handles HTTP layer
   • No GitHub API logic here (that's in github_client.py)
   • Easy to read and maintain
   • Clear separation of concerns

Step 1: Get Your GitHub Personal Access Token
┌─────────────────────────────────────────────────────────────────────┐
│ 🔑 HOW TO GET GITHUB PERSONAL ACCESS TOKEN                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│ 1. Log in to GitHub.com                                             │
│                                                                     │
│ 2. Click your profile picture (top right corner)                    │
│                                                                     │
│ 3. Click "Settings"                                                 │
│                                                                     │
│ 4. Scroll down → Click "Developer Settings" (left sidebar)          │
│                                                                     │
│ 5. Click "Personal Access Tokens" → "Tokens (classic)"              │
│                                                                     │
│ 6. Click "Generate new token (classic)"                             │
│                                                                     │
│ 7. Fill in:                                                         │
│    • Note: github-connector                                         │
│    • Expiration: 90 days (or no expiration)                         │
│                                                                     │
│ 8. Select these scopes:                                             │
│    ┌──────────────┬───────────────────────────────────┐            │
│    │ ✅ repo      │ Read/write repos and create issues │            │
│    │ ✅ user      │ Read your GitHub profile           │            │
│    │ ✅ user:email│ Read your email address            │            │
│    └──────────────┴───────────────────────────────────┘            │
│                                                                     │
│ 9. Click "Generate token"                                           │
│                                                                     │
│ 10. ⚠️ COPY THE TOKEN NOW — GitHub shows it only ONCE!              │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
Step 2: Clone the Repository
# Clone the repository
git clone https://github.com/AbdulKarishma/github-connector.git

# Navigate into the project folder
cd github-connector

Step 3: Create a Virtual Environment
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate

After activation, you should see (venv) in your terminal:
(venv) C:\Users\you\github-connector>

Step 4: Install All Dependencies

pip install -r requirements.txt

This installs:

FastAPI
Uvicorn
Requests
Pydantic
Pydantic-Settings
Python-dotenv

Step 5: Create Your .env File
# Copy the example file
cp .env.example .env

Now open .env in any text editor and add your real values:

GITHUB_TOKEN=ghp_paste_your_token_here
GITHUB_API_BASE_URL=https://api.github.com

▶️ How to Run
Start the Server with python main.py

Expected Output When Server Starts:

2025-04-03 12:00:00 | INFO     | Starting GitHub Cloud Connector API...
2025-04-03 12:00:00 | INFO     | GitHub API Base URL : https://api.github.com
2025-04-03 12:00:00 | INFO     | GitHub Token        : Configured ✓
2025-04-03 12:00:00 | INFO     | API Docs            : http://127.0.0.1:8000/docs
2025-04-03 12:00:00 | INFO     | API is ready to accept requests!
INFO:Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)


Testing the API : 

Option 1: Swagger UI — Best & Easiest Way 
Start the server: python main.py
Open browser → http://127.0.0.1:8000/docs
You will see all endpoints listed with documentation
Click any endpoint
Click "Try it out" button
Fill in the parameters
Click "Execute" button
See the live response below!

┌─────────────────────────────────────────────────────────────────────┐
│                     SWAGGER UI INTERFACE                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  GitHub Cloud Connector API                                         │
│  ─────────────────────────────                                      │
│                                                                     │
│  ▼ General                                                          │
│    ├── GET  /         API overview                                  │
│    └── GET  /health   Health check                                  │
│                                                                     │
│  ▼ User                                                             │
│    └── GET  /user     Get authenticated user                        │
│                                                                     │
│  ▼ Repositories                                                     │
│    └── GET  /repos/{username}   Get user repos                      │
│                                                                     │
│  ▼ Issues                                                           │
│    ├── GET  /issues/{owner}/{repo}   List issues                    │
│    └── POST /create-issue            Create issue                   │
│                                                                     │
│  ▼ Commits                                                          │
│    └── GET  /commits/{owner}/{repo}  Get commits                    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
