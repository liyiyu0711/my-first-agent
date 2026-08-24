# My First Agent

基于 Ollama + Qwen2.5:7B 的轻量级 Agent 系统，集成 MCP 工具系统，支持多轮对话、工具调用和自动评测。

## 项目结构

```
my-first-agent/
├── agent/
│   ├── __init__.py
│   ├── core.py          # Agent 核心逻辑（run_agent）
│   ├── tools.py         # 工具函数定义（已废弃，改用 MCP）
│   └── state.py         # 状态管理
├── tests/
│   └── test_agent.py    # 20 个自动评测用例
├── mcp_server_http.py   # MCP HTTP 服务器
├── mcp_client_http.py   # MCP 客户端测试脚本
├── main.py              # 程序入口
├── pyproject.toml       # 依赖管理
├── uv.lock
└── README.md
```

## 功能

- **公共主线**：Agent Loop、工具调用、状态管理、异常处理、运行追踪
- **MCP 工具系统**：通过 HTTP 提供三个工具
  - `get_current_time`：获取当前时间
  - `calculate`：数学运算（支持浮点数）
  - `echo`：文本回显
- **自动评测**：20 个测试用例全部通过

## 运行环境

- Windows 11 + WSL2 Ubuntu
- Python 3.12+
- Ollama + qwen2.5:7b

## 快速开始

### 1. 启动 Ollama

在 Ubuntu 终端中执行：

```bash
ollama serve
```

### 2. 启动 MCP 服务器

在项目根目录（VSCode 终端）执行：

```bash
uv run uvicorn mcp_server_http:app --host 127.0.0.1 --port 8000 --reload
```

保持该终端运行。

### 3. 运行 Agent

在另一个终端中执行：

```bash
python main.py
```

输入问题后按回车，Agent 会自动判断并调用工具。

### 4. 运行测试

```bash
python main.py
```

（测试用例已集成在 `tests/test_agent.py` 中）

## 测试结果

20 个自动评测任务全部通过，覆盖时间查询、数学计算、文本回显和混合场景。

## 代码仓库

https://github.com/[你的GitHub用户名]/my-first-agent

## 许可证

MIT