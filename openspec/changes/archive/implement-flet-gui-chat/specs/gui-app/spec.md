# Spec: GUI 聊天应用功能要求

## ADDED Requirements

### 1. 现代化聊天界面
#### Scenario: 用户启动程序
- **Given** 程序已启动
- **Then** 应显示一个包含历史对话区域和底部输入框的窗口
- **And** 窗口标题应显示当前模型 ID

### 2. 流式消息渲染
#### Scenario: AI 回复消息
- **Given** 用户已发送问题
- **When** API 开始返回流式内容
- **Then** 界面上的 AI 气泡应实时逐字更新，模拟打字机效果

### 3. 可执行程序打包
#### Scenario: 开发者运行打包脚本
- **Given** 环境已安装 PyInstaller
- **When** 运行 `build.bat`
- **Then** 在 `dist/` 目录下生成单个 `chat_gui.exe`
- **And** 运行 exe 时不应出现命令行黑窗口 (noconsole)
