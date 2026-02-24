"""
工具模块
"""
from .github_api import create_issue, get_latest_issues
from .email_utils import send_email, send_tech_trend_report

__all__ = [
    "create_issue",
    "get_latest_issues",
    "send_email",
    "send_tech_trend_report"
]
