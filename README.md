# Agent Runtime - 暑期考核项目

一个基于 Ollama + Qwen2.5 的轻量级 Agent 系统，支持工具调用和多轮对话。

## 功能

- 获取当前时间（`get_current_time`）
- 数学计算（`calculate`）
- 文本回显（`echo`）

## 运行环境

- Windows 10/11 + WSL2 + Ubuntu
- Python 3.12+
- Ollama + qwen2.5:7b 模型

## 快速开始

### 1. 启动 Ollama

在 Ubuntu 终端中执行：

```bash
ollama serve
```

### 2. 安装依赖

在项目根目录执行：

```bash
uv sync
```

### 3. 运行 Agent

```bash
python main.py
```

输入问题后按回车，Agent 会自动调用工具并返回结果。

## 测试

```bash
python main.py
```

（测试用例已集成在 `tests/test_agent.py` 中）

## 代码仓库

https://github.com/liyiyu0711/my-first-agent