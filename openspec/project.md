# Project Context

## Purpose
开发一个独立的交互式对话脚本 `chat.py`，参考 `processor.py` 的配置逻辑，支持通过命令行与公司内部大模型进行实时、流式的上下文对话。

## Tech Stack
- Python 3.10+
- OpenAI Python SDK
- python-dotenv (环境变量管理)

## Project Conventions

### Code Style
- 遵循 PEP 8 规范。
- 模块化设计：保留现有的处理逻辑，将对话逻辑封装为独立函数。

### Architecture Patterns
- 交互式循环 (REPL)：使用 `while True` 循环获取用户输入。
- 状态管理：在循环中维护 `messages` 列表以支持上下文对话。

### Testing Strategy
- 手动测试终端交互。

## Domain Context
- OpenAI 兼容的 API 交互。
- 自动化素材加工流程。

## Important Constraints
- 必须兼容公司现有的 API 接口和环境变量配置。
- 交互模式应支持流式输出以提升体验。

## External Dependencies
- 公司内部 AI API 接口。
