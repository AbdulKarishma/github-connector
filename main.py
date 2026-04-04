"""
GitHub Cloud Connector — FastAPI Application
============================================
A REST API that integrates with GitHub's API to perform common
repository operations: listing repos, managing issues, fetching commits.

Authentication: Personal Access Token (PAT) via .env file
Documentation:  http://127.0.0.1:8000/docs
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

from config import settings
from github_client import GitHubClient
from models import CreateIssueRequest

# ==================== LOGGING SETUP ====================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)


# ==================== APP LIFESPAN ====================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup validation and graceful shutdown logging"""
    logger.info("Starting GitHub Cloud Connector API...")
    try:
        settings.validate_token()
        logger.info(f"GitHub API Base URL : {settings.GITHUB_API_BASE_URL}")
        logger.info("GitHub Token        : Configured ✓")
        logger.info("API Docs            : http://127.0.0.1:8000/docs")
        logger.info("API is ready to accept requests!")
    except ValueError as e:
        logger.critical(f"Startup failed — {str(e)}")
        raise

    yield  # ← Application runs here

    logger.info("Shutting down GitHub Cloud Connector API. Goodbye!")


# ==================== FASTAPI APP ====================

app = FastAPI(
    title=settings.APP_TITLE,
    description=(
        "A GitHub Cloud Connector that integrates with GitHub REST API v3. "
        "Supports fetching repositories, listing/creating issues, and viewing commits."
    ),
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Single shared GitHub client instance
github = GitHubClient()


# ==================== ROOT ====================

@app.get("/", tags=["General"])
async def root():
    """API overview — lists all available endpoints"""
    return {
        "message": f"Welcome to {settings.APP_TITLE}",
        "version": settings.APP_VERSION,
        "documentation": "/docs",
        "available_endpoints": [
            {"method": "GET",  "path": "/health",               "description": "Health check"},
            {"method": "GET",  "path": "/user",                 "description": "Authenticated user profile"},
            {"method": "GET",  "path": "/repos/{username}",     "description": "Repositories for a user"},
            {"method": "GET",  "path": "/issues/{owner}/{repo}","description": "List repository issues"},
            {"method": "POST", "path": "/create-issue",         "description": "Create a new issue"},
            {"method": "GET",  "path": "/commits/{owner}/{repo}","description": "Recent commits"},
        ]
    }


# ==================== HEALTH ====================

@app.get("/health", tags=["General"])
async def health_check():
    """
    Health check endpoint.
    Verifies the server is running and the GitHub token is configured.
    """
    try:
        settings.validate_token()
        return {
            "status": "healthy",
            "github_token": "configured",
            "github_api": settings.GITHUB_API_BASE_URL
        }
    except ValueError as e:
        raise HTTPException(status_code=503, detail=str(e))


# ==================== USER ====================

@app.get("/user", tags=["User"])
async def get_current_user():
    """
    Get profile of the authenticated GitHub user (token owner).

    > **Note:** `name`, `email`, and `bio` will be `null` if:
    > - The user hasn't filled in those fields on their GitHub profile
    > - For `email`: the PAT must have `user:email` scope AND the email must be set as public
    """
    try:
        logger.info("Fetching authenticated user profile")
        user = github.get_authenticated_user()
        logger.info(f"Retrieved profile for user: {user['username']}")
        return {"success": True, "data": user}
    except Exception as e:
        logger.error(f"Failed to fetch user: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== REPOSITORIES ====================

@app.get("/repos/{username}", tags=["Repositories"])
async def get_repositories(username: str):
    """
    Fetch all public repositories for a GitHub user.
    
    - **username**: Case-sensitive GitHub username
    """
    try:
        logger.info(f"Fetching repositories for: {username}")
        repos = github.get_user_repos(username)
        logger.info(f"Found {len(repos)} repositories for {username}")
        return {"success": True, "count": len(repos), "data": repos}
    except Exception as e:
        logger.error(f"Failed to fetch repos for {username}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== ISSUES ====================

VALID_ISSUE_STATES = {"open", "closed", "all"}


@app.get("/issues/{owner}/{repo}", tags=["Issues"])
async def list_issues(
    owner: str,
    repo: str,
    state: str = Query(default="open", description="Filter by state: open | closed | all")
):
    """
    List issues from a GitHub repository.
    
    - **owner**: Repository owner username or organization
    - **repo**: Repository name
    - **state**: Filter issues by state (`open`, `closed`, `all`)
    """
    if state not in VALID_ISSUE_STATES:
        raise HTTPException(
            status_code=422,
            detail=f"Invalid state '{state}'. Must be one of: {', '.join(VALID_ISSUE_STATES)}"
        )

    try:
        logger.info(f"Fetching '{state}' issues from {owner}/{repo}")
        issues = github.list_issues(owner, repo, state)
        logger.info(f"Found {len(issues)} issues in {owner}/{repo}")
        return {"success": True, "count": len(issues), "state": state, "data": issues}
    except Exception as e:
        logger.error(f"Failed to fetch issues from {owner}/{repo}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/create-issue", tags=["Issues"], status_code=201)
async def create_issue(request: CreateIssueRequest):
    """
    Create a new issue in a GitHub repository.
    
    > **Requires:** PAT with `repo` scope (write access to the repository).
    
    - **owner**: Repository owner
    - **repo**: Repository name  
    - **title**: Issue title (required)
    - **body**: Issue description (optional)
    - **labels**: Labels to apply (optional — labels must already exist in the repo)
    """
    try:
        logger.info(f"Creating issue in {request.owner}/{request.repo}: '{request.title}'")
        issue = github.create_issue(
            owner=request.owner,
            repo=request.repo,
            title=request.title,
            body=request.body,
            labels=request.labels
        )
        logger.info(f"Created issue #{issue['number']} in {request.owner}/{request.repo}")
        return {
            "success": True,
            "message": f"Issue #{issue['number']} created successfully",
            "data": issue
        }
    except Exception as e:
        logger.error(f"Failed to create issue in {request.owner}/{request.repo}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== COMMITS ====================

@app.get("/commits/{owner}/{repo}", tags=["Commits"])
async def get_commits(
    owner: str,
    repo: str,
    limit: int = Query(default=10, ge=1, le=100, description="Number of commits to fetch (1–100)")
):
    """
    Fetch recent commits from a GitHub repository.
    
    - **owner**: Repository owner
    - **repo**: Repository name
    - **limit**: How many commits to return (1–100, default: 10)
    """
    try:
        logger.info(f"Fetching {limit} commits from {owner}/{repo}")
        commits = github.get_commits(owner, repo, limit)
        logger.info(f"Retrieved {len(commits)} commits from {owner}/{repo}")
        return {"success": True, "count": len(commits), "data": commits}
    except Exception as e:
        logger.error(f"Failed to fetch commits from {owner}/{repo}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, log_level="info")