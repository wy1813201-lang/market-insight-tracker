#!/usr/bin/env python3
"""
市场分析系统主入口
"""
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from datetime import datetime
import argparse


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="市场分析系统")
    parser.add_argument(
        "module",
        choices=["stock", "tech", "all"],
        help="运行模块: stock(股市分析), tech(科技趋势), all(全部)"
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="测试模式，不发送真实请求"
    )
    
    args = parser.parse_args()
    
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始执行市场分析系统...")
    print(f"模块: {args.module}")
    print("-" * 50)
    
    if args.module == "stock" or args.module == "all":
        print("\n>>> 运行股市分析模块...")
        try:
            from stock import run_stock_analysis
            result = run_stock_analysis()
            print("✅ 股市分析完成")
        except Exception as e:
            print(f"❌ 股市分析异常: {e}")
            import traceback
            traceback.print_exc()
    
    if args.module == "tech" or args.module == "all":
        print("\n>>> 运行科技趋势模块...")
        try:
            from tech_trend import run_tech_trend_report
            result = run_tech_trend_report()
            print("✅ 科技趋势分析完成")
        except Exception as e:
            print(f"❌ 科技趋势分析异常: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "-" * 50)
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 执行完成")


if __name__ == "__main__":
    main()
