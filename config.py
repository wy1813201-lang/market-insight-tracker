"""
配置模块 - 市场分析系统
使用环境变量获取敏感信息
"""
import os

# GitHub 配置 (环境变量)
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_REPO = os.getenv("GITHUB_REPO", "wy1813201-lang/market-insight-tracker")
GITHUB_OWNER = os.getenv("GITHUB_OWNER", "wy1813201-lang")
GITHUB_REPO_NAME = os.getenv("GITHUB_REPO_NAME", "market-insight-tracker")

# 邮箱配置 (环境变量)
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.qq.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))
EMAIL_ACCOUNT = os.getenv("EMAIL_ACCOUNT", "")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")
EMAIL_TO = os.getenv("EMAIL_TO", "")

# Brave Search API (可选)
BRAVE_API_KEY = os.getenv("BRAVE_API_KEY", "")

# 时区
TIMEZONE = "Asia/Shanghai"

# 股票分析配置
STOCK_CONFIG = {
    "a_stock_count": 3,
    "us_stock_count": 3,
    "min_volume": 100000000,
    "news_keywords": ["财报", "业绩", "突破", "订单", "合作"]
}

# 科技趋势配置
TECH_TREND_CONFIG = {
    "rss_sources": [
        "https://hnrss.org/frontpage",
        "https://www.producthunt.com/feed",
        "https://36kr.com/newsflashes"
    ]
}

# Cron 任务时间
STOCK_ANALYSIS_CRON = "0 9 * * *"
TECH_TREND_CRON = "0 18 * * *"
