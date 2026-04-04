# 🔗 GitHub Cloud Connector

> A production-ready REST API built with **Python + FastAPI** that integrates with GitHub's REST API v3.

---

## 🚀 What is This Project?

**GitHub Cloud Connector** is a backend REST API that connects your application to GitHub's official REST API v3.

Think of it as a **middleman** — instead of calling GitHub API directly, you call this connector.

```mermaid
graph LR
A[Client App] --> B[GitHub Connector FastAPI]
B --> C[GitHub API v3]
C --> B
B --> A
```

### 💡 Real World Use Cases
- Dashboard for GitHub repositories  
- Auto issue creation tools  
- Commit tracking systems  

---

## ⚙️ How It Works

```mermaid
graph TD
A[Client Request] --> B[main.py Routes]
B --> C[github_client.py]
C --> D[GitHub API]
D --> C
C --> B
B --> E[Response to Client]
```

---

## ✅ Features

| Feature | Description |
|--------|------------|
| Authentication | Secure GitHub PAT via `.env` |
| Fetch Repositories | Get all public repositories |
| List Issues | Filter issues (open/closed/all) |
| Create Issues | Create new GitHub issues |
| Fetch Commits | Get recent commits |
| User Profile | Fetch authenticated user |
| Error Handling | Handles API & network errors |
| API Docs | Swagger UI & ReDoc |
| Input Validation | Using Pydantic |
| Logging | Structured logging |

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|-----------|---------|--------|
| Python | 3.8+ | Core language |
| FastAPI | 0.109.0 | API framework |
| Uvicorn | 0.27.0 | ASGI server |
| Requests | 2.31.0 | HTTP calls |
| Pydantic | 2.5.3 | Validation |
| Pydantic-Settings | 2.1.0 | Env management |
| Python-dotenv | 1.0.0 | Load `.env` |

---

## 📁 Project Structure

```text
github-connector/
│
├── .env
├── .env.example
├── .gitignore
│
├── config.py
├── github_client.py
├── models.py
├── main.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone https://github.com/AbdulKarishma/github-connector.git
cd github-connector
```

---

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
```

Activate:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup Environment Variables
```bash
cp .env.example .env
```

Edit `.env`:
```env
GITHUB_TOKEN=your_token_here
GITHUB_API_BASE_URL=https://api.github.com
```

---

## ▶️ Run the Server

```bash
python main.py
```

Access:
- Swagger UI: http://127.0.0.1:8000/docs  
- ReDoc: http://127.0.0.1:8000/redoc  

---

## 🧪 Testing the API

### Swagger UI (Recommended)
1. Open `/docs`  
2. Click any endpoint  
3. Click **Try it out**  
4. Execute request  

---

## 📌 API Endpoints

| Method | Endpoint | Description |
|-------|---------|------------|
| GET | `/` | API info |
| GET | `/health` | Health check |
| GET | `/user` | Auth user |
| GET | `/repos/{username}` | Get repos |
| GET | `/issues/{owner}/{repo}` | List issues |
| POST | `/create-issue` | Create issue |
| GET | `/commits/{owner}/{repo}` | Get commits |

---

## 🔐 Get GitHub Token

1. Go to GitHub Settings  
2. Developer Settings  
3. Personal Access Tokens  
4. Generate new token  

Scopes:
- repo  
- user  
- user:email  

---

## 👩‍💻 Author

**Abdul Karishma Sulthana**

---

## ⭐ Final Note

This project demonstrates:
- Clean architecture  
- API integration  
- Production-ready backend design  

---
