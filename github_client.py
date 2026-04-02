"""
GitHub API Client
Handles all interactions with GitHub's REST API
"""
import requests
from typing import Dict, List, Optional, Any
from config import settings


class GitHubClient:
    """Client for interacting with GitHub API"""
    
    def __init__(self):
        """Initialize the GitHub client with authentication headers"""
        self.base_url = settings.GITHUB_API_BASE_URL
        self.headers = {
            "Authorization": f"token {settings.GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json"
        }
    
    def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        data: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Make an HTTP request to GitHub API
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint (e.g., '/users/octocat/repos')
            data: Optional JSON data for POST requests
            
        Returns:
            JSON response from GitHub API
            
        Raises:
            requests.exceptions.RequestException: If API request fails
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                json=data,
                timeout=10
            )
            
            # Raise exception for bad status codes (4xx, 5xx)
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.HTTPError as e:
            # Handle HTTP errors (401, 404, etc.)
            error_msg = f"GitHub API Error: {e.response.status_code}"
            if e.response.text:
                error_msg += f" - {e.response.json().get('message', e.response.text)}"
            raise Exception(error_msg)
        except requests.exceptions.RequestException as e:
            # Handle network errors
            raise Exception(f"Request failed: {str(e)}")
    
    # ==================== FETCH REPOSITORIES ====================
    
    def get_user_repos(self, username: str) -> List[Dict]:
        """
        Fetch all repositories for a GitHub user
        
        Args:
            username: GitHub username
            
        Returns:
            List of repository objects
        """
        endpoint = f"/users/{username}/repos"
        repos = self._make_request("GET", endpoint)
        
        # Return simplified repo information
        return [
            {
                "name": repo["name"],
                "full_name": repo["full_name"],
                "description": repo["description"],
                "url": repo["html_url"],
                "stars": repo["stargazers_count"],
                "forks": repo["forks_count"],
                "language": repo["language"],
                "created_at": repo["created_at"],
                "updated_at": repo["updated_at"]
            }
            for repo in repos
        ]
    
    # ==================== ISSUES OPERATIONS ====================
    
    def list_issues(self, owner: str, repo: str, state: str = "open") -> List[Dict]:
        """
        List issues from a repository
        
        Args:
            owner: Repository owner (username or org)
            repo: Repository name
            state: Issue state ('open', 'closed', or 'all')
            
        Returns:
            List of issue objects
        """
        endpoint = f"/repos/{owner}/{repo}/issues"
        params = f"?state={state}"
        issues = self._make_request("GET", endpoint + params)
        
        # Return simplified issue information
        return [
            {
                "number": issue["number"],
                "title": issue["title"],
                "state": issue["state"],
                "url": issue["html_url"],
                "created_at": issue["created_at"],
                "updated_at": issue["updated_at"],
                "user": issue["user"]["login"]
            }
            for issue in issues
        ]
    
    def create_issue(
        self, 
        owner: str, 
        repo: str, 
        title: str, 
        body: Optional[str] = None,
        labels: Optional[List[str]] = None
    ) -> Dict:
        """
        Create a new issue in a repository
        
        Args:
            owner: Repository owner
            repo: Repository name
            title: Issue title
            body: Issue description/body (optional)
            labels: List of label names (optional)
            
        Returns:
            Created issue object
        """
        endpoint = f"/repos/{owner}/{repo}/issues"
        
        # Prepare issue data
        issue_data = {"title": title}
        if body:
            issue_data["body"] = body
        if labels:
            issue_data["labels"] = labels
        
        issue = self._make_request("POST", endpoint, data=issue_data)
        
        return {
            "number": issue["number"],
            "title": issue["title"],
            "url": issue["html_url"],
            "state": issue["state"],
            "created_at": issue["created_at"]
        }
    
    # ==================== COMMITS OPERATIONS ====================
    
    def get_commits(
        self, 
        owner: str, 
        repo: str, 
        limit: int = 10
    ) -> List[Dict]:
        """
        Fetch recent commits from a repository
        
        Args:
            owner: Repository owner
            repo: Repository name
            limit: Maximum number of commits to fetch (default: 10)
            
        Returns:
            List of commit objects
        """
        endpoint = f"/repos/{owner}/{repo}/commits"
        params = f"?per_page={limit}"
        commits = self._make_request("GET", endpoint + params)
        
        # Return simplified commit information
        return [
            {
                "sha": commit["sha"][:7],  # Short SHA
                "message": commit["commit"]["message"].split('\n')[0],  # First line only
                "author": commit["commit"]["author"]["name"],
                "date": commit["commit"]["author"]["date"],
                "url": commit["html_url"]
            }
            for commit in commits
        ]
    
    # ==================== USER INFORMATION ====================
    
    def get_authenticated_user(self) -> Dict:
        """
        Get information about the authenticated user (token owner)
        
        Returns:
            User object
        """
        endpoint = "/user"
        user = self._make_request("GET", endpoint)
        
        return {
            "username": user["login"],
            "name": user.get("name"),
            "email": user.get("email"),
            "bio": user.get("bio"),
            "public_repos": user["public_repos"],
            "followers": user["followers"],
            "following": user["following"],
            "created_at": user["created_at"]
        }
