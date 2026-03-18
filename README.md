# Todo CLI - 命令行待办事项管理工具

一个简洁高效的命令行待办事项管理工具，帮助你轻松管理日常任务。

## ✨ 功能特性

- ✅ 添加、删除、完成任务
- 📋 列出所有任务，支持筛选
- 🏷️ 任务分类和优先级设置
- 📅 截止日期提醒
- 💾 JSON 数据持久化存储
- 🎨 彩色终端输出
- 🔍 任务搜索功能

## 📦 安装

```bash
# 克隆项目
git clone https://github.com/yuhcszyt/learn.git
cd learn

# 安装依赖
pip install -r requirements.txt

# 安装为命令行工具
pip install -e .
```

## 🚀 使用方法

### 添加任务
```bash
todo add "完成项目报告" --priority high --category 工作 --due 2024-03-20
```

### 查看任务列表
```bash
todo list                    # 查看所有任务
todo list --status pending   # 查看待办任务
todo list --category 工作     # 按分类筛选
```

### 完成任务
```bash
todo done 1                  # 完成 ID 为 1 的任务
```

### 删除任务
```bash
todo delete 1                # 删除 ID 为 1 的任务
```

### 搜索任务
```bash
todo search "报告"           # 搜索包含"报告"的任务
```

## 📁 项目结构

```
todo-cli/
├── todo_cli/          # 核心代码
│   ├── __init__.py
│   ├── cli.py         # 命令行接口
│   ├── task.py        # 任务模型
│   ├── manager.py     # 任务管理器
│   └── storage.py     # 数据存储
├── tests/             # 测试代码
├── docs/              # 文档
├── data/              # 数据文件
├── requirements.txt   # 依赖
├── setup.py          # 安装配置
└── README.md         # 项目说明
```

## 🛠️ 技术栈

- Python 3.8+
- Click - 命令行框架
- Rich - 终端美化
- Dataclasses - 数据模型

## 📄 许可证

MIT License
