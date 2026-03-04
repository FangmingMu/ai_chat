# api-config Specification

## Purpose
TBD - created by archiving change develop-chat-ui. Update Purpose after archive.
## Requirements
### Requirement: API 配置持久化
系统 MUST 提供一个设置页面，允许用户输入 API URL、API Key 和模型名称。
这些配置 MUST 持久化存储在浏览器的 `localStorage` 中，并在应用重新加载时自动恢复。

#### Scenario: 用户首次保存配置
- **Given**：设置页面为空，且 `localStorage` 中没有存储配置。
- **When**：用户输入 `apiUrl`, `apiKey` 和 `model` 并点击“保存”。
- **Then**：系统应验证输入的有效性，并将其存储在 `localStorage` 中，同时更新应用中的全局配置状态。

#### Scenario: 自动恢复配置
- **Given**：`localStorage` 中已存有配置。
- **When**：用户刷新页面或重新进入应用。
- **Then**：应用应在初始化时自动从 `localStorage` 读取并加载配置。

### Requirement: 配置实时更新
应用 MUST 能够实时检测并应用配置变更，确保用户修改 API 后后续请求能立即使用新配置。

#### Scenario: 修改配置后进行聊天
- **Given**：应用正在运行，且用户刚刚在设置页面修改了 `apiUrl`。
- **When**：用户切换回聊天界面并发送新消息。
- **Then**：应用必须使用新修改的 `apiUrl` 发起网络请求。

