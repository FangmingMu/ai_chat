# Proposal: 开发独立的交互式对话脚本 chat.py

## Context
用户希望根据已有的 `processor.py` 的 API 配置逻辑，开发一个独立的命令行对话脚本 `chat.py`。

## Scope
- 创建一个新的脚本文件 `chat.py`。
- 实现与大模型的对话逻辑，支持保持上下文（Context）。
- 支持流式输出（Streaming Output）。
- 使用与 `processor.py` 相同的环境变量配置。

## Out of Scope
- 开发 GUI 或桌面界面。
- 多轮对话记录的持久化导出。

## Strategy
1. **配置提取**：从 `processor.py` 提取 API 加载和环境变量读取代码。
2. **交互式循环**：在 `chat.py` 中建立 `while True` 循环，处理输入和输出。
3. **流式显示**：使用 `print` 的 `flush=True` 参数实时展示生成的内容。
4. **历史记录管理**：在脚本内存中维护 `messages` 列表以提供上下文对话能力。

## Success Criteria
- 用户可以通过 `python chat.py` 直接与大模型对话。
- 支持流式输出，对话流畅。
- API 配置正确引用环境变量，无需手动输入。
