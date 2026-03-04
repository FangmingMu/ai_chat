# Design: 微信风格 UI 架构

## Color Palette
- **User Bubble**: `#95EC69` (WeChat Green)
- **AI/Assistant Bubble**: `#FFFFFF` (White)
- **Background**: `#F5F5F5` (Light Grey)
- **Text**: `#191919` (Dark Grey)

## Bubble Geometry
- **User**: `border_radius=ft.border_radius.only(top_left=10, bottom_left=10, bottom_right=10, top_right=2)`
- **AI**: `border_radius=ft.border_radius.only(top_left=2, bottom_left=10, bottom_right=10, top_right=10)`

## Message Row Layout
使用 `ft.Row` 包装头像和气泡：
- **User**: `[Bubble, Avatar]` (Right Aligned)
- **AI**: `[Avatar, Bubble]` (Left Aligned)
- 垂直对齐方式设为 `START`。
