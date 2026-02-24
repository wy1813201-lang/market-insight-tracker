"""
科技趋势报告模块 - 专业版 v2
多维度结构化分析
"""
import requests
import re
import json
from datetime import datetime
from typing import List, Dict

RSS_SOURCES = [
    "https://hnrss.org/frontpage",
    "https://www.producthunt.com/feed"
]


def get_trending_topics() -> List[Dict]:
    """热门话题池"""
    return [
        {"keyword": "AI Agent", "category": "AI应用", "desc": "AI Agent 成为新一代交互范式"},
        {"keyword": "Claude Code", "category": "开发工具", "desc": "编程 Agent 改变开发流程"},
        {"keyword": "Manus AI", "category": "AI应用", "desc": "国产 Agent 产品发布"},
        {"keyword": "DeepSeek", "category": "基础模型", "desc": "开源大模型新突破"},
        {"keyword": "MCP Protocol", "category": "基础设施", "desc": "AI 工具互联新标准"},
        {"keyword": "Cursor/Windsurf", "category": "开发工具", "desc": "AI 编程编辑器爆发"},
        {"keyword": "v0/bolt.new", "category": "开发工具", "desc": "AI 生成 UI 工具"},
        {"keyword": "自动化工作流", "category": "效率工具", "desc": "AI 驱动的自动化平台"},
        {"keyword": "RAG/知识库", "category": "AI应用", "desc": "企业知识管理新范式"},
        {"keyword": "小模型/端侧AI", "category": "基础模型", "desc": "端侧部署成新热点"}
    ]


def fetch_rss(url: str, limit: int = 5) -> List[Dict]:
    """获取 RSS"""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        resp = requests.get(url, headers=headers, timeout=8)
        resp.encoding = 'utf-8'
        
        items = re.findall(r'<item>(.*?)</item>', resp.text, re.DOTALL)
        results = []
        
        for item in items[:limit]:
            title = re.search(r'<title><!\[CDATA\[(.*?)\]\]></title>', item)
            if not title:
                title = re.search(r'<title>(.*?)</title>', item)
            
            link = re.search(r'<link>(.*?)</link>', item)
            
            if title:
                results.append({
                    "title": title.group(1),
                    "link": link.group(1) if link else ""
                })
        return results
    except:
        return []


def analyze_multi_dimensional(topics: List[Dict], news: List[Dict]) -> str:
    """多维度结构化分析"""
    
    news_summary = "\n".join([n.get('title', '')[:80] for n in news[:12]])
    
    prompt = f"""你是一个专业的科技行业分析师。请根据以下信息，生成一份结构化极强的多维度科技趋势分析报告。

## 热门话题
{chr(10).join([f"- {t['keyword']} ({t['category']}): {t['desc']}" for t in topics])}

## 最新新闻
{news_summary}

## 报告要求

请按以下结构生成报告，每个维度都要有量化评估：

### 一、赛道评估矩阵（必选）
对每个核心赛道从以下5个维度打分（1-5分）：
1. **市场热度** - 当前讨论热度、资本关注度
2. **技术成熟度** - 落地程度、是否可商用
3. **入门门槛** - 个人/小团队能否切入
4. **变现潜力** - 商业化路径清晰度
5. **时间窗口** - 红利期还能持续多久

### 二、竞争格局分析
- 巨头布局（Big Tech）
- 创业公司机会
- 开源生态

### 三、人才与技能需求
- 哪些技能需求增长快
- 薪资趋势

### 四、风险评估
- 技术风险
- 政策监管风险
- 市场竞争风险

### 五、机会分级
- S级：强烈建议关注（高收益、低门槛）
- A级：值得关注
- B级：观望

### 六、具体行动建议
针对个人开发者，给出3个月内的具体行动清单

格式要求：
- 使用表格呈现评分矩阵
- 使用 emoji 增加可读性
- 结论要简洁有力
- 禁止车轱辘话
"""

    try:
        url = "http://47.253.7.24:3000/v1/chat/completions"
        headers = {"Content-Type": "application/json", "Authorization": "Bearer sk-olS7fz7Ea8NgPKyCV2Q5CsjXSF0GrtUkxhI7x89kekvwGjG1"}
        
        data = {
            "model": "claude-opus-4-6",
            "messages": [
                {"role": "system", "content": "你是一个专业的科技行业分析师，擅长结构化分析和量化评估。报告必须使用表格，结论明确，逻辑清晰。"},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 3000,
            "temperature": 0.7
        }
        
        resp = requests.post(url, headers=headers, json=data, timeout=90)
        if resp.status_code == 200:
            result = resp.json()
            return result['choices'][0]['message']['content']
    except Exception as e:
        return f"LLM调用失败: {e}"
    
    return "分析暂时不可用"


def generate_report() -> str:
    """生成完整报告"""
    print("📊 收集数据中...")
    
    # 获取话题
    topics = get_trending_topics()
    
    # 获取新闻
    all_news = []
    for source in RSS_SOURCES:
        news = fetch_rss(source)
        all_news.extend(news)
    
    print(f"   话题: {len(topics)}, 新闻: {len(all_news)}")
    
    # LLM 多维度分析
    print("🤖 多维度分析中...")
    analysis = analyze_multi_dimensional(topics, all_news)
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    # 构建报告
    report = f"""<html>
<head>
    <meta charset="utf-8">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; max-width: 900px; margin: 0 auto; padding: 20px; background: #f5f7fa; }}
        .container {{ background: white; border-radius: 12px; padding: 30px; box-shadow: 0 2px 12px rgba(0,0,0,0.08); }}
        h1 {{ color: #1a1a2e; border-bottom: 3px solid #4361ee; padding-bottom: 12px; margin-bottom: 24px; }}
        h2 {{ color: #2d3436; margin-top: 32px; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid #eee; }}
        h3 {{ color: #4895ef; margin-top: 20px; }}
        .tag {{ display: inline-block; padding: 3px 10px; border-radius: 12px; font-size: 12px; margin-right: 6px; }}
        .tag-s {{ background: #d4edda; color: #155724; font-weight: bold; }}
        .tag-a {{ background: #cce5ff; color: #004085; }}
        .tag-b {{ background: #fff3cd; color: #856404; }}
        .topic-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 12px; margin: 16px 0; }}
        .topic-card {{ background: #f8f9fa; padding: 12px; border-radius: 8px; border-left: 4px solid #4361ee; }}
        .topic-card .cat {{ color: #666; font-size: 12px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 16px 0; }}
        th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid #eee; }}
        th {{ background: #f8f9fa; font-weight: 600; color: #333; }}
        .score {{ font-weight: bold; }}
        .score-5 {{ color: #28a745; }}
        .score-4 {{ color: #20c997; }}
        .score-3 {{ color: #ffc107; }}
        .score-2 {{ color: #fd7e14; }}
        .score-1 {{ color: #dc3545; }}
        .action-item {{ background: #e7f5ff; padding: 10px 14px; border-radius: 6px; margin: 8px 0; border-left: 4px solid #4361ee; }}
        .disclaimer {{ background: #fff3cd; padding: 16px; border-radius: 8px; font-size: 14px; color: #856404; margin-top: 24px; }}
        .news-list {{ list-style: none; padding: 0; }}
        .news-item {{ padding: 8px 0; border-bottom: 1px solid #eee; }}
        .news-item a {{ color: #4361ee; text-decoration: none; }}
        .news-item a:hover {{ text-decoration: underline; }}
        .meta {{ color: #666; font-size: 12px; margin-top: 4px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 科技趋势深度分析 - {today}</h1>
        
        <h2>📋 热门话题概览</h2>
        <div class="topic-grid">
"""
    
    for t in topics:
        report += f"""
            <div class="topic-card">
                <div class="cat">{t['category']}</div>
                <strong>{t['keyword']}</strong>
                <div class="meta">{t['desc']}</div>
            </div>
"""
    
    report += f"""
        </div>
        
        <h2>📊 多维度深度分析</h2>
        {analysis.replace(chr(10), '<br>').replace('|', '<td>').replace('\\n', '<tr><td>')}
        
        <h2>📰 原始资讯</h2>
        <ul class="news-list">
"""
    
    for n in all_news[:8]:
        report += f"""
            <li class="news-item">
                <a href="{n.get('link', '')}" target="_blank">{n.get('title', '')}</a>
            </li>
"""
    
    report += f"""
        </ul>
        
        <div class="disclaimer">
            <strong>⚠️ 免责声明：</strong>本报告仅供参考分析，不构成任何投资建议。科技领域变化迅速，请自行评估风险与机会。
        </div>
        
        <p style="color: #999; font-size: 12px; margin-top: 30px;">
            生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </p>
    </div>
</body>
</html>
"""
    
    return report


def run() -> Dict:
    """运行"""
    from utils.email_utils import send_email
    
    try:
        report = generate_report()
        subject = f"[深度分析] 科技趋势 {datetime.now().strftime('%Y-%m-%d')}"
        result = send_email(subject, report)
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "error": str(e)}


if __name__ == "__main__":
    print(generate_report()[:3000])
