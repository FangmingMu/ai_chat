# Design: Flet 桌面聊天 GUI 架构

## UI Components
- **MainPage**: 包含 `ListView` 展示消息流。
- **MessageBubble**: 自定义 Container，支持用户（右侧）和 AI（左侧）不同样式。
- **InputArea**: `TextField` 配合 `IconButton`。

## Flow
1. 用户输入并点击发送。
2. UI 立即显示用户消息。
3. 启动 `async` 任务调用 API。
4. API 返回流式数据，逐字符更新 UI 中的 AI 消息气泡。
5. 自动滚动到最底部。

## Packaging
- `PyInstaller --noconsole --onefile --icon=app.ico main.py`
