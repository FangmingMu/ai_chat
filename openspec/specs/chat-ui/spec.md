# chat-ui Specification

## Purpose
TBD - created by archiving change develop-chat-ui. Update Purpose after archive.
## Requirements
### Requirement: 消息流式输出
桌面应用 MUST 支持流式输出体验，即在接收后端 API 响应时，实时动态地在界面上显示文本，而非等待整个请求完成后一次性显示。

#### Scenario: 发送消息并接收流式响应
- **Given** 用户在基于 PyQt 的输入框中输入消息并点击“发送”
- **When** 应用通过 `qasync` 成功发起异步请求到配置的 `apiUrl`
- **Then** 聊天列表应立即显示用户的微信风格气泡消息
- **And** 为助手消息创建一个占位符，随着数据流的到达，在 GUI 线程中持续追加并更新该占位符的文本内容

### Requirement: 界面交互美化
聊天界面 MUST 采用 PyQt6 实现，具备现代感和微信风格，包括清晰的消息区分、不规则圆角的气泡、输入框动画以及自动滚动功能。

#### Scenario: 消息发送后的自动滚动
- **Given** PyQt 聊天界面的 `QScrollArea` 中消息内容超过当前可视区域
- **When** 新的流式数据持续追加到最后一条助手消息
- **Then** 系统应确保滚动条始终自动向下滚动到最底部，以便用户实时看到生成的内容

#### Scenario: 微信风格气泡渲染
- **Given** 应用正在渲染一条新消息
- **When** 该消息被添加到界面中
- **Then** 用户消息 MUST 显示在右侧且背景为浅绿色
- **And** 助手消息 MUST 显示在左侧且背景为白色
- **And** 气泡 MUST 具有非对称的圆角（靠近头像的一侧较尖锐）

