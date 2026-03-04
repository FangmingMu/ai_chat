# Spec: 配置页面功能要求

## ADDED Requirements

### 1. 运行时配置修改
#### Scenario: 用户修改 API 地址
- **Given** 用户已进入设置界面
- **When** 用户修改了 API Base URL 并点击保存
- **Then** 程序应显示“设置已保存”提示
- **And** 下一次发送消息时，API 请求应发送至新的地址

### 2. 配置持久化
#### Scenario: 程序重启
- **Given** 用户之前已经通过 GUI 修改过 API Key
- **When** 用户关闭并重新打开程序
- **Then** 设置界面应显示之前修改后的 Key
- **And** 程序应直接使用该 Key 进行对话，无需重新输入

### 3. 配置优先级
#### Scenario: 初始启动
- **Given** 存在 `.env` 文件且没有 GUI 历史配置
- **Then** 程序应默认加载 `.env` 中的值作为初始配置
