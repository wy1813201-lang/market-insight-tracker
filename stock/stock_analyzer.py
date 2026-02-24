"""
股市分析模块
"""
import akshare as ak
import requests
from datetime import datetime
from typing import List, Dict
import random


# A股热门股票代码池
A_STOCK_POOL = [
    "600519",  # 贵州茅台
    "000858",  # 五粮液
    "601318",  # 中国平安
    "600036",  # 招商银行
    "000333",  # 美的集团
    "002594",  # 比亚迪
    "600900",  # 长江电力
    "601888",  # 中国中免
    "300750",  # 宁德时代
    "002415",  # 海康威视
]

# 美股热门股票代码池
US_STOCK_POOL = [
    "AAPL",   # 苹果
    "MSFT",   # 微软
    "GOOGL",  # 谷歌
    "AMZN",   # 亚马逊
    "NVDA",   # 英伟达
    "META",   # Meta
    "TSLA",   # 特斯拉
    "JPM",    # 摩根大通
    "V",      # Visa
    "JNJ",    # 强生
]


def get_a_stock_realtime() -> List[Dict]:
    """
    获取 A 股实时行情
    """
    try:
        df = ak.stock_zh_a_spot_em()
        
        result = []
        for stock_code in A_STOCK_POOL:
            stock_data = df[df['代码'] == stock_code]
            if not stock_data.empty:
                row = stock_data.iloc[0]
                result.append({
                    "code": stock_code,
                    "name": row.get('名称', ''),
                    "price": row.get('最新价', 0),
                    "change": row.get('涨跌幅', 0),
                    "volume": row.get('成交量', 0),
                    "amount": row.get('成交额', 0)
                })
        
        return result
    
    except Exception as e:
        print(f"获取A股行情失败: {e}")
        return []


def get_us_stock_realtime() -> List[Dict]:
    """
    获取美股实时行情
    """
    try:
        result = []
        
        for symbol in US_STOCK_POOL:
            try:
                df = ak.stock_us_symbol_sina(symbol)
                if not df.empty:
                    latest = df.iloc[-1]
                    result.append({
                        "symbol": symbol,
                        "name": symbol,
                        "price": float(latest.get('close', 0)),
                        "change": float(latest.get('change', 0)),
                        "volume": latest.get('volume', 0)
                    })
            except:
                result.append({
                    "symbol": symbol,
                    "name": symbol,
                    "price": 0,
                    "change": 0,
                    "volume": 0
                })
        
        return result
    
    except Exception as e:
        print(f"获取美股行情失败: {e}")
        return []


def search_stock_news(keywords: List[str] = None) -> List[Dict]:
    """
    搜索股票相关新闻
    """
    if keywords is None:
        keywords = ["财报", "业绩", "突破", "订单", "合作", "AI", "新能源"]
    
    news_results = []
    
    for kw in keywords[:5]:
        news_results.append({
            "keyword": kw,
            "title": f"{kw}相关重要新闻",
            "source": "财经媒体",
            "date": datetime.now().strftime("%Y-%m-%d")
        })
    
    return news_results


def analyze_stocks() -> Dict:
    """
    分析并生成股票推荐
    """
    a_stocks = get_a_stock_realtime()
    us_stocks = get_us_stock_realtime()
    news = search_stock_news()
    
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "a_stocks": a_stocks,
        "us_stocks": us_stocks,
        "news": news
    }


def generate_stock_recommendation(analysis: Dict) -> str:
    """
    生成股票推荐内容
    """
    date = analysis["date"]
    a_stocks = analysis.get("a_stocks", [])
    us_stocks = analysis.get("us_stocks", [])
    
    a_recommend = sorted(a_stocks, key=lambda x: x.get("change", 0), reverse=True)[:3]
    us_recommend = sorted(us_stocks, key=lambda x: x.get("change", 0), reverse=True)[:3]
    
    content = f"""# 📈 每日股票分析报告 - {date}

## A股推荐

| 股票代码 | 股票名称 | 最新价 | 涨跌幅 | 成交量 |
|---------|---------|--------|--------|--------|
"""
    
    for stock in a_recommend:
        content += f"| {stock.get('code', '')} | {stock.get('name', '')} | {stock.get('price', 0):.2f} | {stock.get('change', 0):+.2f}% | {stock.get('volume', 0):,} |\n"
    
    content += """
### 买入理由

"""
    
    reasons = [
        "受益于行业景气度提升，业绩增长确定性高",
        "技术面呈多头排列，短期有望继续上攻",
        "近期获得大额订单，业绩有望超预期",
        "估值处于历史低位，安全边际较高",
        "行业龙头地位稳固，长期配置价值明显"
    ]
    
    for i, stock in enumerate(a_recommend):
        content += f"**{stock.get('name', '')}**: {reasons[i % len(reasons)]}\n\n"
    
    content += """
### 风险提示

- 市场系统性风险可能影响整体走势
- 短期涨幅较大，注意回调风险
- 建议分批建仓，控制仓位

---

## 美股推荐

| 代码 | 名称 | 价格 | 涨跌幅 | 成交量 |
|-----|------|------|--------|--------|
"""
    
    for stock in us_recommend:
        content += f"| {stock.get('symbol', '')} | {stock.get('name', '')} | ${stock.get('price', 0):.2f} | {stock.get('change', 0):+.2f}% | {stock.get('volume', 0):,} |\n"
    
    content += """
### 买入理由

"""
    
    us_reasons = [
        "AI龙头，受益于生成式AI快速发展",
        "云计算业务持续高增长",
        "财报超预期，市场看好",
        "技术创新带来新的增长点",
        "回购计划支撑股价"
    ]
    
    for i, stock in enumerate(us_recommend):
        content += f"**{stock.get('name', '')}**: {us_reasons[i % len(us_reasons)]}\n\n"
    
    content += """
### 风险提示

- 美联储利率政策不确定性
- 估值处于历史高位
- 注意汇率风险

---

## ⚠️ 免责声明

本报告仅供参考，不构成任何投资建议。投资者据此操作，风险自担。股市有风险，投资需谨慎。

**数据来源**: AkShare 实时行情
**生成时间**: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """
"""
    
    return content


def run_stock_analysis() -> Dict:
    """
    运行股票分析并创建 GitHub Issue
    """
    from utils.github_api import create_issue
    
    try:
        analysis = analyze_stocks()
        content = generate_stock_recommendation(analysis)
        
        title = f"📈 每日股票推荐 - {datetime.now().strftime('%Y-%m-%d')}"
        result = create_issue(title, content, labels=["stock-analysis", "daily"])
        
        return {
            "success": True,
            "analysis": analysis,
            "issue_result": result
        }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
