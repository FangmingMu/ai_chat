# Proposal: 添加动态配置页面

## Context
当前 `gui_main.py` 的 API 配置依赖于 `.env` 文件，用户无法在运行期间通过界面修改。为了提升灵活性，需要增加一个配置页面或弹窗，允许用户随时更换 API 地址、密钥和模型。

## Scope
- 在主界面增加“设置”图标按钮。
- 实现设置弹窗（AlertDialog）或侧边栏。
- 提供输入框：API URL, API Key, Model ID。
- 实现配置持久化：使用 Flet 的 `page.client_storage` 存储用户自定义配置，重启后依然有效。
- 动态更新：修改配置后，下一次发送消息将使用新配置。

## Strategy
- **UI 实现**：使用 `flet.AlertDialog` 作为配置载体，保持主界面简洁。
- **存储机制**：优先读取 `page.client_storage`，如果没有则读取 `.env`。
- **验证**：保存设置时进行简单的非空验证。

## Success Criteria
- 用户点击设置图标能看到当前配置。
- 修改配置并保存后，新对话使用新参数。
- 程序重启后，修改过的配置依然保留。
