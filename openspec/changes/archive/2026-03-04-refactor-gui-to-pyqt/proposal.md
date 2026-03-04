# Change: Refactor GUI from Flet to PyQt6

## Why
当前的桌面端应用基于 `flet` 框架构建，用户反馈使用过程中遇到各种麻烦和不便。为了提高应用的稳定性和可维护性，提供更原生、更强大的桌面端 GUI 体验，决定放弃 `flet`，使用成熟的 `PyQt6` 进行重构。

## What Changes
- 移除 `flet` 相关依赖。
- 引入 `PyQt6` 作为核心 GUI 框架。
- 引入 `qasync` 处理在 PyQt 事件循环中的 `asyncio` 异步网络请求（与 OpenAI API 交互）。
- 重新实现聊天主界面：包括消息气泡渲染、输入区域及自动滚动功能。
- 保留已实现的微信风格 UI 设计（颜色、气泡样式、布局对齐）。

## Impact
- Affected specs: `chat-ui`
- Affected code: `gui_main.py` 和 `requirements.txt`
