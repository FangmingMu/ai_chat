# Tasks: Flet 桌面聊天程序开发

## 环境配置与初始化
- [x] 创建 Python 虚拟环境并安装 `flet`, `openai`。 <!-- id: setup-flet-venv -->
- [x] 初始化 `main.py` 基础框架。 <!-- id: init-flet-app -->
- [x] 配置应用的窗口大小、标题和图标。 <!-- id: flet-app-shell -->

## 设置与配置功能 (Settings Panel)
- [x] 实现 Flet 的配置对话框 (AlertDialog)。 <!-- id: flet-settings-dialog -->
- [x] 支持 API URL、Key 和 Model 的持久化读写。 <!-- id: flet-config-storage -->
- [x] 确保 API Key 在输入框中使用 `password=True`。 <!-- id: flet-key-security -->

## 聊天界面开发 (Chat UI)
- [x] 开发高度定制的消息气泡组件。 <!-- id: flet-message-bubble -->
- [x] 开发输入框及发送操作（支持 Enter 键发送）。 <!-- id: flet-chat-input -->
- [x] 实现消息列表的自动滚动逻辑。 <!-- id: flet-auto-scroll -->

## API 集成与流式处理 (API Integration)
- [x] 封装异步 OpenAI 客户端请求工具类。 <!-- id: flet-api-client -->
- [x] 实现异步流式消息拉取并在 UI 逐步展示。 <!-- id: flet-streaming-render -->

## UI 优化与交互打磨
- [x] 完善亮暗主题自适应切换。 <!-- id: flet-theme-toggle -->
- [x] 优化界面边距和颜色，使其具有高级感。 <!-- id: flet-ui-polish -->

## 打包与发布验证 (Packaging)
- [x] 编写打包脚本或执行命令生成可执行文件。 <!-- id: flet-packaging -->
- [x] 在打包后的环境中测试程序的完整运行（API 调用及配置保存）。 <!-- id: flet-verify-exe -->
