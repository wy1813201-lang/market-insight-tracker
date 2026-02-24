# 📊 市场洞察追踪系统

自动化市场分析系统，包含股市分析和科技趋势报告两个模块。

## 📁 项目结构

```
market-insight-tracker/
├── config.py              # 配置文件
├── main.py                # 主入口
├── setup_cron.py          # Cron 配置脚本
├── requirements.txt       # 依赖
├── README.md             # 说明文档
├── stock/                # 股市分析模块
│   └── __init__.py
├── tech_trend/           # 科技趋势模块
│   └── __init__.py
└── utils/                # 工具模块
    └── __init__.py
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 测试运行

```bash
# 测试股市分析
python main.py stock

# 测试科技趋势
python main.py tech

# 运行全部
python main.py all
```

### 3. 设置定时任务

```bash
# 设置每日 9:00 和 18:00 运行
python setup_cron.py setup

# 查看当前定时任务
python setup_cron.py list

# 移除定时任务
python setup_cron.py remove
```

## ⚙️ 配置

编辑 `config.py` 修改以下配置：

- **GitHub Token**: GitHub API 令牌
- **GitHub Repo**: 存储 Issue 的仓库
- **邮箱配置**: SMTP 服务器和账户
- **股票分析关键词**: 自定义搜索关键词
- **科技趋势关键词**: 自定义搜索关键词

## 📋 模块说明

### 股市分析 (每天 9:00)

- 使用 akshare 获取 A股/美股实时行情
- 通过搜索引擎获取相关新闻
- 分析并生成股票推荐报告
- 自动创建 GitHub Issue 记录

### 科技趋势报告 (每天 18:00)

- 搜索科技/自动化相关关键词
- 分析热门话题和上升趋势
- 生成个人机会建议
- 发送邮件到指定邮箱

## ⚠️ 免责声明

本系统仅供学习和参考，不构成任何投资建议。投资者据此操作，风险自担。

## 📝 日志

- 股市分析日志: `logs/stock.log`
- 科技趋势日志: `logs/tech.log`
