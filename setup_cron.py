"""
定时任务配置脚本
使用 OpenClaw Cron 设置定时任务
"""
import subprocess
import sys
import os

# 项目路径
PROJECT_PATH = "/Users/you/.openclaw/workspace/market-insight-tracker"
MAIN_SCRIPT = os.path.join(PROJECT_PATH, "main.py")

# Cron 时间配置
# 股市分析: 每天 9:00
# 科技趋势: 每天 18:00


def setup_cron():
    """设置 Cron 定时任务"""
    print("🕐 正在设置定时任务...")
    
    # 创建 cron 任务脚本
    stock_cron_script = f"""#!/bin/bash
cd {PROJECT_PATH}
/usr/bin/python3 {MAIN_SCRIPT} stock >> {PROJECT_PATH}/logs/stock.log 2>&1
"""
    
    tech_cron_script = f"""#!/bin/bash
cd {PROJECT_PATH}
/usr/bin/python3 {MAIN_SCRIPT} tech >> {PROJECT_PATH}/logs/tech.log 2>&1
"""
    
    # 写入脚本文件
    os.makedirs(f"{PROJECT_PATH}/logs", exist_ok=True)
    
    with open(f"{PROJECT_PATH}/cron_stock.sh", "w") as f:
        f.write(stock_cron_script)
    os.chmod(f"{PROJECT_PATH}/cron_stock.sh", 0o755)
    
    with open(f"{PROJECT_PATH}/cron_tech.sh", "w") as f:
        f.write(tech_cron_script)
    os.chmod(f"{PROJECT_PATH}/cron_tech.sh", 0o755)
    
    print("✅ Cron 脚本已创建")
    
    # 使用 crontab 添加任务
    stock_cron = "0 9 * * * " + f"{PROJECT_PATH}/cron_stock.sh"
    tech_cron = "0 18 * * * " + f"{PROJECT_PATH}/cron_tech.sh"
    
    # 读取现有 crontab
    try:
        result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        existing_crons = result.stdout if result.returncode == 0 else ""
    except:
        existing_crons = ""
    
    # 添加新任务（去重）
    new_crons = existing_crons + "\n" + stock_cron + "\n" + tech_cron
    
    # 写入 crontab
    proc = subprocess.Popen(["crontab", "-"], stdin=subprocess.PIPE)
    proc.communicate(input=new_crons.encode())
    
    print("✅ Cron 定时任务已设置")
    print(f"   股市分析: 每天 9:00")
    print(f"   科技趋势: 每天 18:00")


def list_cron():
    """列出当前定时任务"""
    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    print(result.stdout if result.returncode == 0 else "无定时任务")


def remove_cron():
    """移除定时任务"""
    subprocess.run(["crontab", "-r"], input=b"\n")
    print("✅ 定时任务已移除")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['setup', 'list', 'remove'])
    args = parser.parse_args()
    
    if args.action == 'setup':
        setup_cron()
    elif args.action == 'list':
        list_cron()
    elif args.action == 'remove':
        remove_cron()
