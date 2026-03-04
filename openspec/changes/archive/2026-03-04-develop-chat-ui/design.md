# Design: Flet 桌面聊天程序设计

## System Overview
- 架构类型：Flet 桌面应用 (Desktop App)。
- 核心模块：
    - `App Shell (main.py)`：程序的入口，管理页面布局和主状态。
    - `UI Manager (ui_elements.py)`：封装消息气泡、输入框、设置弹窗组件。
    - `API Provider (provider.py)`：使用 OpenAI SDK 的 `AsyncOpenAI` 客户端执行异步流式请求。
    - `Storage (store.py)`：通过 `page.client_storage` 读写加密或本地明文配置。

## Core Patterns
- **异步页面更新**：使用 `asyncio` 和 `page.update_async()` 实时更新消息流。
- **配置持久化**：配置将保存到用户的 `client_storage`（对应本地特定文件夹）。
- **事件驱动 UI**：发送按钮触发流式拉取并在界面逐步展示。

## Data Structures
- 消息历史记录：`List[ChatMessage]`
- API 配置：`Config(base_url, api_key, model)`

## External Systems
- OpenAI 兼容的流式 API 接口。

## UI Aesthetics (Flet Specific)
- **主题设置**：使用 `flet.Theme(color_scheme_seed=flet.Colors.BLUE)` 确保界面美感。
- **自定义气泡**：利用 `flet.Container` 的圆角和渐变实现高级对话效果。
- **交互细节**：包含鼠标悬停效果、发送按钮点击动效。

## Packaging Plan
- 使用 `flet build windows` 命令或 `pyinstaller --noconsole --onefile` 打包。
