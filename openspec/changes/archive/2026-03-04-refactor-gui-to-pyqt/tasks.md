## 1. Implementation
- [x] 1.1 更新 `requirements.txt`：移除 `flet`，添加 `PyQt6` 和 `qasync`。
- [x] 1.2 编写 `gui_main.py` 的基础骨架：使用 `PyQt6` 创建主窗口和基本布局。
- [x] 1.3 实现聊天区域：使用 `QScrollArea` 和自定义气泡 Widget 实现仿微信风格（颜色、非对称气泡、左右布局、头像）。
- [x] 1.4 实现输入区域：添加 `QTextEdit` 输入框和“发送”按钮，并处理快捷键（回车发送，Shift+回车换行）。
- [x] 1.5 集成大模型 API 与异步渲染：通过 `qasync` 桥接 PyQt 的事件循环和 `AsyncOpenAI`，实现流式输出并在界面上实时追加。
- [x] 1.6 验证功能：测试消息收发、流式打字机效果以及界面的自动滚动。
