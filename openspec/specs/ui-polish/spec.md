# ui-polish Specification

## Purpose
TBD - created by archiving change enhance-chat-ui-wechat-style. Update Purpose after archive.
## Requirements
### Requirement: 微信风格色彩与背景
系统必须 (MUST) 使用微信经典的浅灰色作为背景，并使用浅绿色作为用户消息气泡的背景色。
#### Scenario: 进入聊天界面
- **Given** 应用已启动
- **Then** 聊天列表背景应呈现浅灰色 (#F5F5F5)
- **And** 用户消息气泡应为浅绿色 (#95EC69)

### Requirement: 气泡与头像布局
系统必须 (MUST) 采用侧边头像和气泡的左右非对称布局。
#### Scenario: 消息显示
- **Given** 收到一条新消息
- **When** 消息在列表中渲染
- **Then** 应在气泡侧边显示对应角色的圆形头像
- **And** 用户消息应靠右排列，AI 消息应靠左排列

### Requirement: 异形圆角效果
消息气泡必须 (MUST) 支持不对称圆角。
#### Scenario: 气泡形状确认
- **Given** 渲染消息气泡
- **Then** 气泡应具有圆润的边角
- **And** 指向头像一侧的角应比其他三个角更尖锐，以模拟“指针”效果

