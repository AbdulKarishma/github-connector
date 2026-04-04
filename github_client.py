"""
GitHub API Client
Handles all HTTP interactions with GitHub's REST API.
Separates API communication logic from the web layer.
"""
import requests
from typing import Dict, List, Optional, Any
from config import settings
import logging

logger = logging.getLogger(__name__)


class GitHubClient:
    """
    Wrapper around GitHub REST API v3.
    
    All methods return clean, simplified dictionaries — not raw GitHub responses.
    This ensures our API consumers get consistent, minimal data structures.
    """

    def __init__(self):
        self.base_url = settings.GITHUB_API_BASE_URL
        self.headers = {
            "Authorization": f"token {settings.GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json",
            "X-GitHub-Api-Version": "2022-11-28"
        }

    # ==================== PRIVATE HELPERS ====================

    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict] = None,
        data: Optional[Dict] = None
    ) -> Any:
        """
        Core HTTP request method used by all public methods.
        
        Args:
            method:   HTTP verb (GET, POST, PATCH, etc.)
            endpoint: GitHub API path e.g. '/users/octocat/repos'
            params:   Query parameters dict (replaces manual string building)
            data:     JSON body for POST/PATCH requests
            
        Returns:
            Parsed JSON response

        Raises:
            Exception: Wraps HTTP errors with descriptive messages
        """
        url = f"{self.base_url}{endpoint}"

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                params=params,        #  Use params dict instead of manual ?key=val strings
                json=data,
                timeout=10
            )
            response.raise_for_status()
            
            # Handle 204 No Content (no body to parse)
            if response.status_code == 204:
                return {}
            
            return response.json()

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code
            try:
                github_message = e.response.json().get("message", e.response.text)
            except Exception:
                github_message = e.response.text
            
            raise Exception(f"GitHub API Error {status_code}: {github_message}")

        except requests.exceptions.Timeout:
            raise Exception("Request timed out. GitHub API did not respond in time.")

        except requests.exceptions.ConnectionError:
            raise Exception("Network error. Could not connect to GitHub API.")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Unexpected request error: {str(e)}")

    # ==================== USER ====================

    def get_authenticated_user(self) -> Dict:
        """
        Fetch profile of the authenticated user (token owner).
        
        Note: 'name', 'email', 'bio' will be null if the user hasn't
        filled them in on their GitHub profile. Email also requires
        'user:email' scope on the Personal Access Token.
        
        Returns:
            Dict with user profile fields
        """
        user = self._make_request("GET", "/user")

        return {
            "username": user["login"],
            "name": user.get("name"),               # null if not set on profile
            "email": user.get("email"),             # null if private or PAT lacks user:email scope
            "bio": user.get("bio"),                 # null if not set on profile
            "public_repos": user["public_repos"],
            "followers": user["followers"],
            "following": user["following"],
            "created_at": user["created_at"],
            "profile_url": user["html_url"]
        }

    # ==================== REPOSITORIES ====================

    def get_user_repos(self, username: str) -> List[Dict]:
        """
        Fetch all public repositories for a GitHub user.
        
        Args:
            username: GitHub username
            
        Returns:
            List of simplified repository objects
        """
        repos = self._make_request("GET", f"/users/{username}/repos")

        return [
            {
                "name": repo["name"],
                "full_name": repo["full_name"],
                "description": repo.get("description"),
                "url": repo["html_url"],
                "stars": repo["stargazers_count"],
                "forks": repo["forks_count"],
                "language": repo.get("language"),
                "created_at": repo["created_at"],
                "updated_at": repo["updated_at"]
            }
            for repo in repos
        ]

    # ==================== ISSUES ====================

    def list_issues(self, owner: str, repo: str, state: str = "open") -> List[Dict]:
        """
        List issues for a repository.
        
        Args:
            owner: Repository owner
            repo:  Repository name
            state: 'open', 'closed', or 'all'
            
        Returns:
            List of simplified issue objects
        """
        issues = self._make_request(
            "GET",
            f"/repos/{owner}/{repo}/issues",
            params={"state": state}         #  Clean params dict
        )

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
            if "pull_request" not in issue  #  GitHub issues endpoint also returns PRs — filter them out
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
        Create a new issue in a repository.
        Requires write access (token must have 'repo' scope).
        
        Args:
            owner:  Repository owner
            repo:   Repository name
            title:  Issue title (required)
            body:   Issue description (optional)
            labels: Label names to apply (optional)
            
        Returns:
            Created issue object
        """
        issue_data: Dict[str, Any] = {"title": title}
        if body:
            issue_data["body"] = body
        if labels:
            issue_data["labels"] = labels

        issue = self._make_request("POST", f"/repos/{owner}/{repo}/issues", data=issue_data)

        return {
            "number": issue["number"],
            "title": issue["title"],
            "state": issue["state"],
            "url": issue["html_url"],
            "created_at": issue["created_at"]
        }

    # ==================== COMMITS ====================

    def get_commits(self, owner: str, repo: str, limit: int = 10) -> List[Dict]:
        """
        Fetch recent commits from a repository.
        
        Args:
            owner: Repository owner
            repo:  Repository name
            limit: Number of commits to retrieve (1–100)
            
        Returns:
            List of simplified commit objects
        """
        commits = self._make_request(
            "GET",
            f"/repos/{owner}/{repo}/commits",
            params={"per_page": limit}      #  Clean params dict
        )

        return [
            {
                "sha": commit["sha"][:7],
                "message": commit["commit"]["message"].split("\n")[0],  # First line only
                "author": commit["commit"]["author"]["name"],
                "date": commit["commit"]["author"]["date"],
                "url": commit["html_url"]
            }
            for commit in commits
        ]