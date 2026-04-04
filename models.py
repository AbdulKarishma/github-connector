"""
Pydantic Models
Defines request and response schemas for the API
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List


# ==================== REQUEST MODELS ====================

class CreateIssueRequest(BaseModel):
    """Request body for creating a GitHub issue"""
    owner: str = Field(..., description="Repository owner (username or organization)")
    repo: str = Field(..., description="Repository name")
    title: str = Field(..., min_length=1, description="Issue title")
    body: Optional[str] = Field(None, description="Issue description (optional)")
    labels: Optional[List[str]] = Field(None, description="Labels to apply (optional)")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "owner": "octocat",
                "repo": "Hello-World",
                "title": "Bug: App crashes on startup",
                "body": "Steps to reproduce: ...",
                "labels": ["bug", "high-priority"]
            }
        }
    )


# ==================== RESPONSE MODELS ====================

class RepositoryResponse(BaseModel):
    """Simplified repository data returned to the client"""
    name: str
    full_name: str
    description: Optional[str]
    url: str
    stars: int
    forks: int
    language: Optional[str]
    created_at: str
    updated_at: str


class IssueResponse(BaseModel):
    """Simplified issue data returned to the client"""
    number: int
    title: str
    state: str
    url: str
    created_at: str
    updated_at: str
    user: str


class CommitResponse(BaseModel):
    """Simplified commit data returned to the client"""
    sha: str
    message: str
    author: str
    date: str
    url: str


class UserResponse(BaseModel):
    """GitHub user profile data"""
    username: str
    name: Optional[str] = Field(None, description="Full name (null if not set on GitHub profile)")
    email: Optional[str] = Field(None, description="Public email (null if private or not set)")
    bio: Optional[str] = Field(None, description="Bio (null if not set on GitHub profile)")
    public_repos: int
    followers: int
    following: int
    created_at: str
    profile_url: str