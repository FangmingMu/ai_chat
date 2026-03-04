## Context
因为用户反馈 `flet` 在使用上遇到各种问题，决定使用更原生的 `PyQt6` 框架替换当前的 `flet` 进行桌面 GUI 开发，同时需要保留流式输出和微信风格气泡体验。

## Goals / Non-Goals
- Goals:
  - 使用 `PyQt6` 完全替换 `flet`。
  - 保留现有的微信气泡风格 UI 体验（颜色、圆角）。
  - 保留现有的与 OpenAI API 兼容的流式对话功能。
- Non-Goals:
  - 增加不相关的诸如历史记录持久化、多轮并发请求等新功能。

## Decisions
- Decision: 使用 `PyQt6` 作为 UI 框架，利用 `QWidget` 构建自定义的聊天气泡，并使用 `QScrollArea` 作为消息列表。
- Decision: 使用 `qasync` 库。这是由于 OpenAI SDK (`AsyncOpenAI`) 依赖 `asyncio` 的事件循环，而 `PyQt` 本身有自己的事件循环。`qasync` 可以完美桥接这两者，使得我们可以直接在 PyQt 中使用 `async/await` 语法调用 LLM 流式接口，而不会阻塞 GUI 线程。

## Risks / Trade-offs
- 相比 `flet`，使用 PyQt 构建复杂的非对称圆角气泡和流式富文本可能需要更多的自定义渲染代码。
- 缓解方案: 通过重写 `paintEvent` 或者使用精心的 StyleSheet (QSS) 来实现气泡效果。

## Migration Plan
1. 修改 `requirements.txt`。
2. 重写 `gui_main.py` 的全部内容，彻底剥离 Flet。
