"""
GitHub API 工具模块
"""
import requests
from config import GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO_NAME


def create_issue(title: str, body: str, labels: list = None) -> dict:
    """
    创建 GitHub Issue
    """
    url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO_NAME}/issues"
    
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    data = {
        "title": title,
        "body": body,
    }
    
    if labels:
        data["labels"] = labels
    
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 201:
        return {"success": True, "data": response.json()}
    else:
        return {"success": False, "error": response.text, "status_code": response.status_code}


def get_latest_issues(state: str = "open", per_page: int = 5) -> list:
    """
    获取最新的 Issue 列表
    """
    url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO_NAME}/issues"
    
    params = {
        "state": state,
        "per_page": per_page,
        "sort": "created",
        "direction": "desc"
    }
    
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code == 200:
        return response.json()
    else:
        return []
