"""
科技趋势报告模块
通过搜索和RSS获取科技资讯，生成趋势报告
"""
from datetime import datetime
import config
from utils import send_email
import requests
import json


def search_tech_trends() -> list:
    """搜索科技趋势"""
    keywords = config.TECH_TREND_CONFIG.get('search_keywords', [])
    all_results = []
    
    for keyword in keywords:
        try:
            # 使用 Brave Search API
            url = "https://api.search.brave.com/res/v1/web/search"
            headers = {
                "Accept": "application/json",
                "X-Subscription-Token": config.BRAVE_API_KEY if config.BRAVE_API_KEY else ""
            }
            params = {
                "q": keyword,
                "count": 5
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get('web', {}).get('results', [])
                for r in results:
                    all_results.append({
                        'title': r.get('title', ''),
                        'url': r.get('url', ''),
                        'snippet': r.get('description', '')
                    })
        except Exception as e:
            print(f"搜索 {keyword} 失败: {e}")
    
    # 如果没有API key，使用模拟数据作为后备
    if not all_results:
        print("⚠️ 使用模拟数据（未配置 Brave API Key）")
        all_results = [
            {'title': 'AI Agents: The Next Frontier in Automation', 'url': 'https://example.com/ai-agents', 'snippet': 'AI agents are revolutionizing how we automate tasks...'},
            {'title': 'GPT-5 Rumors and What It Means for Business', 'url': 'https://example.com/gpt5', 'snippet': 'The next generation of LLMs promises...'},
            {'title': 'Low-Code Platforms Gain Enterprise Traction', 'url': 'https://example.com/lowcode', 'snippet': 'More enterprises adopting low-code solutions...'},
            {'title': 'Machine Learning in Edge Computing', 'url': 'https://example.com/edge-ml', 'snippet': 'Edge ML is becoming more accessible...'},
            {'title': 'The Rise of Autonomous AI Workers', 'url': 'https://example.com/auto-ai', 'snippet': 'Companies are deploying AI workers...'},
        ]
    
    # 去重并返回
    seen = set()
    unique_results = []
    for item in all_results:
        if item.get('url') not in seen:
            seen.add(item.get('url'))
            unique_results.append(item)
    
    return unique_results[:15]


def analyze_trends(results: list) -> dict:
    """分析趋势数据"""
    # 热门话题 TOP 5
    top_topics = []
    for item in results[:5]:
        top_topics.append({
            'title': item.get('title', ''),
            'url': item.get('url', ''),
            'snippet': item.get('snippet', '')[:150]
        })
    
    # 上升趋势（根据关键词匹配）
    rising_trends = []
    trend_keywords = ['AI', 'GPT', '自动化', 'agent', 'LLM', 'machine learning', 'deep learning']
    
    for item in results:
        title = item.get('title', '').lower()
        for kw in trend_keywords:
            if kw.lower() in title and len(rising_trends) < 5:
                rising_trends.append({
                    'topic': kw,
                    'title': item.get('title', ''),
                    'url': item.get('url', '')
                })
                break
    
    # 机会分析
    opportunities = [
        {
            'area': 'AI 应用开发',
            '门槛': '中等',
            '建议': '关注垂直领域应用，如AI客服、内容生成'
        },
        {
            'area': '自动化工具',
            '门槛': '低',
            '建议': '学习自动化脚本，如Python自动化、浏览器自动化'
        },
        {
            'area': '数据科学',
            '门槛': '高',
            '建议': '需要扎实数学基础，适合长期发展'
        }
    ]
    
    return {
        'top_topics': top_topics,
        'rising_trends': rising_trends,
        'opportunities': opportunities
    }


def generate_tech_report() -> tuple:
    """生成科技趋势报告"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    print("🔍 正在搜索科技趋势...")
    results = search_tech_trends()
    print(f"   获取到 {len(results)} 条趋势信息")
    
    analysis = analyze_trends(results)
    
    # 构建报告
    report_lines = [
        f"# 🔬 科技趋势报告 - {today}",
        "",
        "---",
        "",
        "## 📌 本期热门话题 TOP 5",
        ""
    ]
    
    for i, topic in enumerate(analysis['top_topics'], 1):
        report_lines.extend([
            f"### {i}. {topic['title']}",
            f"> {topic['snippet']}",
            f"[阅读更多]({topic['url']})",
            ""
        ])
    
    report_lines.extend([
        "---",
        "",
        "## 🚀 上升趋势",
        ""
    ])
    
    if analysis['rising_trends']:
        for trend in analysis['rising_trends']:
            report_lines.extend([
                f"- **{trend['topic']}**: {trend['title']}",
                f"  [链接]({trend['url']})",
                ""
            ])
    else:
        report_lines.append("- 暂无明显上升趋势")
        report_lines.append("")
    
    report_lines.extend([
        "---",
        "",
        "## 💡 个人机会建议",
        ""
    ])
    
    for opp in analysis['opportunities']:
        report_lines.extend([
            f"### {opp['area']}",
            f"- **门槛**: {opp['门槛']}",
            f"- **建议**: {opp['建议']}",
            ""
        ])
    
    report_lines.extend([
        "---",
        "",
        "## 🎯 本周重点关注",
        "",
        "1. **AI  Agents**: 关注自主AI代理的发展",
        "2. **自动化工作流**: 无代码/低代码平台",
        "3. **大模型应用**: 基于LLM的应用层创新",
        "4. **数据隐私**: 隐私计算和联邦学习",
        "",
        "---",
        "",
        "⚠️ **免责声明**: 本报告仅供参考，不构成投资建议。",
        "",
        f"*报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*"
    ])
    
    return "\n".join(report_lines), analysis


def run_tech_trend_report():
    """运行科技趋势报告"""
    print("="*50)
    print("🚀 开始生成科技趋势报告...")
    print("="*50)
    
    report, analysis = generate_tech_report()
    
    # 发送邮件
    today = datetime.now().strftime("%Y-%m-%d")
    subject = f"[市场洞察] {today} - 科技趋势报告"
    
    email_sent = send_email(subject, report)
    
    if email_sent:
        print(f"✅ 科技趋势报告已发送")
    else:
        print("❌ 邮件发送失败")
    
    return report


if __name__ == "__main__":
    run_tech_trend_report()
