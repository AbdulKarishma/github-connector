# 🚀 GitHub Cloud Connector

A REST API built with FastAPI to interact with GitHub's API. This project demonstrates authentication, API integration, error handling, and clean code structure.

## 📋 Features

- ✅ **Authentication**: Secure GitHub Personal Access Token (PAT) authentication
- ✅ **Fetch Repositories**: Get all repositories for any GitHub user
- ✅ **List Issues**: View issues from any repository (filter by open/closed/all)
- ✅ **Create Issues**: Create new issues in repositories
- ✅ **Fetch Commits**: Get recent commits from any repository
- ✅ **User Info**: Get authenticated user details
- ✅ **Error Handling**: Comprehensive error handling for API failures
- ✅ **Interactive Documentation**: Auto-generated API docs with Swagger UI

## 🛠️ Tech Stack

- **Backend**: Python 3.8+
- **Framework**: FastAPI
- **HTTP Client**: Requests
- **Server**: Uvicorn
- **Configuration**: Python-dotenv

## 📁 Project Structure

```
github-connector/
├── .env                 # Environment variables (GitHub token)
├── .gitignore          # Git ignore file
├── main.py             # FastAPI application with endpoints
├── github_client.py    # GitHub API client logic
├── config.py           # Configuration and settings
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🚀 Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- GitHub account
- GitHub Personal Access Token

### 2. Get GitHub Personal Access Token

1. Go to [GitHub Settings → Developer Settings](https://github.com/settings/tokens)
2. Click "Personal access tokens" → "Tokens (classic)"
3. Click "Generate new token (classic)"
4. Give it a name (e.g., "GitHub Connector")
5. Select scopes:
   - `repo` (Full control of private repositories)
   - `user` (Read user profile data)
6. Click "Generate token"
7. **Copy the token immediately** (you won't see it again!)

### 3. Clone and Setup Project

```bash
# Clone the repository (or download the files)
cd github-connector

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Configure Environment Variables

1. Open the `.env` file
2. Replace `your_github_token_here` with your actual GitHub token:

```env
GITHUB_TOKEN=ghp_your_actual_token_here
GITHUB_USERNAME=your_github_username
```

**⚠️ IMPORTANT**: Never commit the `.env` file to Git! It's already in `.gitignore`.

## ▶️ How to Run

### Start the Server

```bash
# Make sure virtual environment is activated
python main.py
```

Or alternatively:

```bash
uvicorn main:app --reload
```

You should see:
```
✅ Configuration validated successfully
✅ GitHub API Base URL: https://api.github.com
✅ GitHub Token: Configured

🚀 API is ready!
📖 Documentation available at: http://127.0.0.1:8000/docs
```

### Access the API

- **API Base URL**: http://127.0.0.1:8000
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc

## 📡 API Endpoints

### 1. Get API Info
```
GET /
```
Returns welcome message and available endpoints.

**Example Response:**
```json
{
  "message": "Welcome to GitHub Cloud Connector API",
  "version": "1.0.0",
  "endpoints": { ... }
}
```

---

### 2. Get Authenticated User
```
GET /user
```
Returns information about the user who owns the GitHub token.

**Example Response:**
```json
{
  "success": true,
  "data": {
    "username": "octocat",
    "name": "The Octocat",
    "public_repos": 8,
    "followers": 1000,
    "following": 50
  }
}
```

**Test with cURL:**
```bash
curl http://127.0.0.1:8000/user
```

---

### 3. Get User Repositories
```
GET /repos/{username}
```

**Parameters:**
- `username` (path): GitHub username

**Example Request:**
```bash
curl http://127.0.0.1:8000/repos/octocat
```

**Example Response:**
```json
{
  "success": true,
  "count": 8,
  "data": [
    {
      "name": "Hello-World",
      "full_name": "octocat/Hello-World",
      "description": "My first repository",
      "url": "https://github.com/octocat/Hello-World",
      "stars": 100,
      "language": "JavaScript"
    }
  ]
}
```

---

### 4. List Repository Issues
```
GET /issues/{owner}/{repo}?state=open
```

**Parameters:**
- `owner` (path): Repository owner
- `repo` (path): Repository name
- `state` (query, optional): Filter by state (`open`, `closed`, `all`). Default: `open`

**Example Request:**
```bash
curl "http://127.0.0.1:8000/issues/octocat/Hello-World?state=all"
```

**Example Response:**
```json
{
  "success": true,
  "count": 5,
  "state": "all",
  "data": [
    {
      "number": 1,
      "title": "Bug in login",
      "state": "open",
      "url": "https://github.com/octocat/Hello-World/issues/1",
      "user": "octocat"
    }
  ]
}
```

---

### 5. Create New Issue
```
POST /create-issue
```

**Request Body:**
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "title": "Bug: Application crashes",
  "body": "When I click the submit button, the app crashes.",
  "labels": ["bug", "urgent"]
}
```

**Example with cURL:**
```bash
curl -X POST "http://127.0.0.1:8000/create-issue" \
  -H "Content-Type: application/json" \
  -d '{
    "owner": "your-username",
    "repo": "your-repo",
    "title": "Test Issue from API",
    "body": "This is a test issue created via the API"
  }'
```

**Example Response:**
```json
{
  "success": true,
  "message": "Issue created successfully",
  "data": {
    "number": 42,
    "title": "Bug: Application crashes",
    "url": "https://github.com/octocat/Hello-World/issues/42",
    "state": "open"
  }
}
```

---

### 6. Get Repository Commits
```
GET /commits/{owner}/{repo}?limit=10
```

**Parameters:**
- `owner` (path): Repository owner
- `repo` (path): Repository name
- `limit` (query, optional): Number of commits (1-100). Default: 10

**Example Request:**
```bash
curl "http://127.0.0.1:8000/commits/octocat/Hello-World?limit=5"
```

**Example Response:**
```json
{
  "success": true,
  "count": 5,
  "data": [
    {
      "sha": "abc1234",
      "message": "Fix login bug",
      "author": "octocat",
      "date": "2024-01-15T10:30:00Z",
      "url": "https://github.com/octocat/Hello-World/commit/abc1234"
    }
  ]
}
```

---

### 7. Health Check
```
GET /health
```
Check if the API and GitHub connection are working.

**Example Response:**
```json
{
  "status": "healthy",
  "message": "GitHub Connector API is running",
  "github_api": "connected"
}
```

## 🧪 Testing the API

### Option 1: Interactive Swagger UI

1. Start the server
2. Open http://127.0.0.1:8000/docs
3. Click on any endpoint
4. Click "Try it out"
5. Fill in parameters
6. Click "Execute"

### Option 2: cURL Commands

See examples above for each endpoint.

### Option 3: Python Requests

```python
import requests

# Get user info
response = requests.get("http://127.0.0.1:8000/user")
print(response.json())

# Get repositories
response = requests.get("http://127.0.0.1:8000/repos/octocat")
print(response.json())
```

### Option 4: Postman

1. Import endpoints from http://127.0.0.1:8000/openapi.json
2. Test each endpoint

## 🔒 Security Best Practices

✅ **Token stored in `.env` file** (not hardcoded)  
✅ **`.env` file in `.gitignore`** (won't be committed)  
✅ **Token validated on startup** (catches configuration errors early)  
✅ **HTTPS used for GitHub API** (all communication encrypted)  

## 🛡️ Error Handling

The API includes comprehensive error handling:

- **401 Unauthorized**: Invalid GitHub token
- **404 Not Found**: Repository or user doesn't exist
- **403 Forbidden**: No permission to access resource
- **422 Validation Error**: Invalid request parameters
- **500 Server Error**: Unexpected errors (with detailed messages)

Example error response:
```json
{
  "detail": "GitHub API Error: 404 - Repository not found"
}
```

## 📊 Code Quality Features

- ✅ **Modular design**: Separated concerns (API, client, config)
- ✅ **Type hints**: Full typing support with Pydantic
- ✅ **Docstrings**: Comprehensive documentation in code
- ✅ **Error handling**: Try-catch blocks with meaningful messages
- ✅ **Clean naming**: Descriptive variable and function names
- ✅ **DRY principle**: Reusable `_make_request` method

## 🎬 Demo Video (Optional)

**What to show in 2-3 minute demo:**

1. **Introduction** (10s)
   - "Hi, this is my GitHub Cloud Connector API"

2. **Show Code Structure** (20s)
   - Show project files in VS Code
   - Highlight main.py, github_client.py

3. **Show Configuration** (15s)
   - Show .env file (blur token!)
   - Show config.py loading it

4. **Run the Application** (15s)
   - Run `python main.py`
   - Show startup logs

5. **Test Endpoints** (60s)
   - Open http://127.0.0.1:8000/docs
   - Test GET /user
   - Test GET /repos/{username}
   - Test POST /create-issue
   - Show created issue on GitHub

6. **Show Error Handling** (20s)
   - Try invalid username
   - Show error response

7. **Conclusion** (10s)
   - "All endpoints working, error handling implemented"

## 🤝 Contributing

This is an assignment project, but feedback is welcome!

## 📝 License

This project is for educational purposes.

## 👨‍💻 Author

[Your Name]
- GitHub: [@yourusername]
- Email: your.email@example.com

---

**Built with ❤️ using FastAPI and GitHub API**
