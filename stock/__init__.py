"""
股市分析模块
使用 akshare 获取实时行情，通过搜索获取新闻
"""
import akshare as ak
from datetime import datetime
import requests
import config
from utils.github_api import create_issue as create_github_issue
import json


# 免责声明
DISCLAIMER = """
---
⚠️ **免责声明**
本报告仅供参考，不构成任何投资建议。投资者据此操作，风险自担。
股市有风险，投资需谨慎。
"""


def get_a_stock_hot() -> list:
    """获取A股热点股票"""
    try:
        # 获取A股实时行情
        df = ak.stock_zh_a_spot_em()
        # 按成交量排序，取前20
        df_sorted = df.sort_values('成交量', ascending=False).head(20)
        
        stocks = []
        for _, row in df_sorted.iterrows():
            stocks.append({
                'code': row['代码'],
                'name': row['名称'],
                'price': row['最新价'],
                'change': row['涨跌幅'],
                'volume': row['成交量'],
                'turnover': row['成交额']
            })
        return stocks
    except Exception as e:
        print(f"获取A股数据失败: {e}")
        return []


def get_us_stock_hot() -> list:
    """获取美股热门股票"""
    try:
        # 获取美股实时行情
        df = ak.stock_us_spot_em()
        # 按成交量排序
        df_sorted = df.sort_values('成交量', ascending=False).head(20)
        
        stocks = []
        for _, row in df_sorted.iterrows():
            stocks.append({
                'code': row['代码'],
                'name': row['名称'],
                'price': row['最新价'],
                'change': row['涨跌幅'],
                'volume': row['成交量']
            })
        return stocks
    except Exception as e:
        print(f"获取美股数据失败: {e}")
        return []


def search_stock_news(stock_name: str) -> list:
    """搜索股票相关新闻"""
    # 使用 Brave Search API 或模拟数据
    try:
        url = "https://api.search.brave.com/res/v1/web/search"
        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": config.BRAVE_API_KEY if config.BRAVE_API_KEY else ""
        }
        params = {
            "q": f"{stock_name} 股票 新闻 财报",
            "count": 3
        }
        
        response = requests.get(url, headers=headers, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            results = data.get('web', {}).get('results', [])
            news = []
            for r in results[:3]:
                news.append({
                    'title': r.get('title', ''),
                    'url': r.get('url', ''),
                    'snippet': r.get('description', '')[:100]
                })
            return news
    except Exception as e:
        print(f"搜索新闻失败: {e}")
    
    # 后备：返回空列表
    return []


def analyze_stock(stock_info: dict, market: str = "A股") -> dict:
    """分析单只股票"""
    stock_name = stock_info['name']
    news = search_stock_news(stock_name)
    
    # 简单分析逻辑
    change = stock_info.get('change', 0)
    
    # 买入理由
    buy_reasons = []
    if change > 0:
        buy_reasons.append("今日上涨，表现强势")
    if change < 3:
        buy_reasons.append("涨幅适中，有回调机会")
    if news:
        buy_reasons.append(f"有相关新闻: {news[0]['title'][:30]}...")
    
    # 风险提示
    risks = []
    if change > 5:
        risks.append("涨幅较大，注意回调风险")
    if change < -3:
        risks.append("下跌趋势，谨慎抄底")
    risks.append("市场整体波动风险")
    risks.append("建议设置止损位")
    
    return {
        'name': stock_info['name'],
        'code': stock_info['code'],
        'price': stock_info.get('price', 'N/A'),
        'change': stock_info.get('change', 'N/A'),
        'buy_reasons': buy_reasons,
        'risks': risks,
        'news': news
    }


def generate_stock_report() -> str:
    """生成股市分析报告"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    # 获取数据
    print("📈 正在获取A股数据...")
    a_stocks = get_a_stock_hot()
    print(f"   获取到 {len(a_stocks)} 只A股")
    
    print("📈 正在获取美股数据...")
    us_stocks = get_us_stock_hot()
    print(f"   获取到 {len(us_stocks)} 只美股")
    
    # 分析股票
    report_lines = [
        f"# 📊 每日股票分析报告 - {today}",
        "",
        "## 📈 A股推荐",
        ""
    ]
    
    # A股分析
    a_count = config.STOCK_CONFIG.get('a_stock_count', 3)
    for i, stock in enumerate(a_stocks[:a_count], 1):
        analysis = analyze_stock(stock, "A股")
        report_lines.extend([
            f"### {i}. {analysis['name']} ({analysis['code']})",
            f"- **当前价格**: {analysis['price']}",
            f"- **涨跌幅**: {analysis['change']}%",
            f"- **买入理由**:",
            *[f"  - {reason}" for reason in analysis['buy_reasons']],
            f"- **风险提示**:",
            *[f"  - {risk}" for risk in analysis['risks']],
            ""
        ])
    
    # 美股分析
    report_lines.extend([
        "## 🌎 美股推荐",
        ""
    ])
    
    us_count = config.STOCK_CONFIG.get('us_stock_count', 3)
    for i, stock in enumerate(us_stocks[:us_count], 1):
        analysis = analyze_stock(stock, "美股")
        report_lines.extend([
            f"### {i}. {analysis['name']} ({analysis['code']})",
            f"- **当前价格**: ${analysis['price']}",
            f"- **涨跌幅**: {analysis['change']}%",
            f"- **买入理由**:",
            *[f"  - {reason}" for reason in analysis['buy_reasons']],
            f"- **风险提示**:",
            *[f"  - {risk}" for risk in analysis['risks']],
            ""
        ])
    
    # 添加免责声明
    report_lines.append(DISCLAIMER)
    
    return "\n".join(report_lines)


def run_stock_analysis():
    """运行股市分析"""
    print("="*50)
    print("🚀 开始股市分析...")
    print("="*50)
    
    report = generate_stock_report()
    
    # 创建 GitHub Issue
    today = datetime.now().strftime("%Y-%m-%d")
    title = f"📊 每日股票分析 - {today}"
    
    issue_url = create_github_issue(title, report, labels=["股票分析", "每日报告"])
    
    if issue_url:
        print(f"✅ 股市分析完成，Issue: {issue_url}")
    else:
        print("❌ 股市分析失败")
    
    return report


if __name__ == "__main__":
    run_stock_analysis()
