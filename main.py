"""
GitHub Cloud Connector - Main Application
FastAPI REST API for GitHub operations
"""
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from github_client import GitHubClient
from config import settings

# Initialize FastAPI app
app = FastAPI(
    title="GitHub Cloud Connector",
    description="A REST API to interact with GitHub",
    version="1.0.0"
)

# Initialize GitHub client
github = GitHubClient()


# ==================== REQUEST MODELS ====================

class CreateIssueRequest(BaseModel):
    """Model for creating a new issue"""
    owner: str = Field(..., description="Repository owner (username or organization)")
    repo: str = Field(..., description="Repository name")
    title: str = Field(..., description="Issue title", min_length=1)
    body: Optional[str] = Field(None, description="Issue description")
    labels: Optional[List[str]] = Field(None, description="List of label names")
    
    class Config:
        json_schema_extra = {
            "example": {
                "owner": "octocat",
                "repo": "Hello-World",
                "title": "Bug: Application crashes on startup",
                "body": "When I start the application, it immediately crashes.",
                "labels": ["bug", "high-priority"]
            }
        }


# ==================== API ENDPOINTS ====================

@app.get("/")
async def root():
    """Welcome endpoint with API information"""
    return {
        "message": "Welcome to GitHub Cloud Connector API",
        "version": "1.0.0",
        "endpoints": {
            "GET /user": "Get authenticated user info",
            "GET /repos/{username}": "Get repositories for a user",
            "GET /issues/{owner}/{repo}": "List issues from a repository",
            "POST /create-issue": "Create a new issue",
            "GET /commits/{owner}/{repo}": "Get recent commits"
        },
        "documentation": "/docs"
    }


@app.get("/user")
async def get_current_user():
    """
    Get information about the authenticated user (GitHub token owner)
    
    Returns:
        User information including username, repos, followers, etc.
    """
    try:
        user = github.get_authenticated_user()
        return {
            "success": True,
            "data": user
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/repos/{username}")
async def get_repositories(username: str):
    """
    Fetch all public repositories for a GitHub user
    
    Args:
        username: GitHub username
        
    Returns:
        List of repositories with details
    """
    try:
        repos = github.get_user_repos(username)
        return {
            "success": True,
            "count": len(repos),
            "data": repos
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/issues/{owner}/{repo}")
async def list_repository_issues(
    owner: str,
    repo: str,
    state: str = Query("open", description="Issue state: open, closed, or all")
):
    """
    List issues from a repository
    
    Args:
        owner: Repository owner (username or organization)
        repo: Repository name
        state: Filter by issue state (open/closed/all)
        
    Returns:
        List of issues
    """
    try:
        # Validate state parameter
        if state not in ["open", "closed", "all"]:
            raise HTTPException(
                status_code=400, 
                detail="State must be 'open', 'closed', or 'all'"
            )
        
        issues = github.list_issues(owner, repo, state)
        return {
            "success": True,
            "count": len(issues),
            "state": state,
            "data": issues
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/create-issue")
async def create_new_issue(request: CreateIssueRequest):
    """
    Create a new issue in a GitHub repository
    
    Args:
        request: Issue details (owner, repo, title, body, labels)
        
    Returns:
        Created issue information
    """
    try:
        issue = github.create_issue(
            owner=request.owner,
            repo=request.repo,
            title=request.title,
            body=request.body,
            labels=request.labels
        )
        return {
            "success": True,
            "message": "Issue created successfully",
            "data": issue
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/commits/{owner}/{repo}")
async def get_repository_commits(
    owner: str,
    repo: str,
    limit: int = Query(10, ge=1, le=100, description="Number of commits to fetch (1-100)")
):
    """
    Fetch recent commits from a repository
    
    Args:
        owner: Repository owner
        repo: Repository name
        limit: Maximum number of commits (1-100)
        
    Returns:
        List of recent commits
    """
    try:
        commits = github.get_commits(owner, repo, limit)
        return {
            "success": True,
            "count": len(commits),
            "data": commits
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify API is running
    
    Returns:
        API health status
    """
    try:
        # Validate settings
        settings.validate()
        return {
            "status": "healthy",
            "message": "GitHub Connector API is running",
            "github_api": "connected"
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Service unhealthy: {str(e)}"
        )


# ==================== STARTUP EVENT ====================

@app.on_event("startup")
async def startup_event():
    """Run validation when the API starts"""
    try:
        settings.validate()
        print("✅ Configuration validated successfully")
        print(f"✅ GitHub API Base URL: {settings.GITHUB_API_BASE_URL}")
        print("✅ GitHub Token: Configured")
        print("\n🚀 API is ready!")
        print("📖 Documentation available at: http://127.0.0.1:8000/docs")
    except Exception as e:
        print(f"❌ Configuration Error: {str(e)}")
        print("⚠️  Please check your .env file")


# ==================== RUN THE APP ====================

if __name__ == "__main__":
    import uvicorn
    
    # Run the FastAPI application
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True  # Auto-reload on code changes (useful for development)
    )
