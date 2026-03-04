# Tasks: 添加动态配置页面

- [x] 逻辑重构：提取配置管理逻辑，支持从 `client_storage` 加载。 `id: task-config-logic`
- [x] UI 增加设置按钮：在主页面 AppBar 或右上角添加图标。 `id: task-settings-icon`
- [x] 实现设置弹窗：包含 URL、Key、Model 的输入框及保存按钮。 `id: task-settings-dialog`
- [x] 实现持久化存储：保存操作将数据写入 `page.client_storage`。 `id: task-persistence`
- [x] 动态更新 Client：确保配置变更后能正确初始化 OpenAI 客户端。 `id: task-client-update`
- [ ] 验证：手动测试修改配置后的 API 调用。 `id: task-verify`
