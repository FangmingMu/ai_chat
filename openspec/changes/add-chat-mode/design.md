# Design: 独立对话脚本 chat.py 设计

## System Overview
- 架构：单文件交互式脚本。
- 模块：
    - `Config Loader`：从 `.env` 加载环境变量（`API_KEY`, `BASE_URL`, `MODEL_ID`）。
    - `Conversation Loop`：处理用户输入并展示 AI 回复。

## Core Patterns
- **流式对话**：调用 `openai` 的流式接口，逐个 token 打印回复。
- **上下文管理**：内存中维护对话列表，每次请求发送完整的历史对话。

## Key Logic
- 初始化 `OpenAI` 客户端。
- 使用 `while True` 获取输入。
- 输入 `exit`, `quit` 或 `clear` 进行程序退出或会话清空。
- `response` 使用 `stream=True` 并通过迭代器解析 `chunk.choices[0].delta.content`。

## UI Aesthetics
- 极简终端 UI。
- 使用不同前缀（如 `User:`, `AI:`）区分角色。
