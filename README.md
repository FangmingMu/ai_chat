# AI 聊天助手 (AI Chat Assistant)

基于 Python 和 PyQt6 框架开发的现代化 AI 聊天助手，支持原生桌面窗口交互与流式对话渲染。

## 🚀 功能特性

-   **原生桌面 UI**：基于成熟的 PyQt6 构建，提供极致流畅的 Windows 桌面体验。
-   **实时流式输出**：通过 `qasync` 桥接异步 IO，实现打字机效果，对话即时且不阻塞界面。
-   **标准简约设计**：采用圆角矩形气泡、角色标签（You/AI）和极简输入栏，观感清晰。
-   **智能自动滚动**：对话生成过程中，列表始终锁定在最底部。
-   **Markdown 兼容**：AI 回复支持基础的 Markdown 格式排版。
-   **CLI 模式**：保留轻量级的命令行聊天脚本。
-   **配置管理**：通过 `.env` 文件安全管理 API 密钥。

## 🛠️ 技术栈

-   **UI 框架**: [PyQt6](https://www.riverbankcomputing.com/software/pyqt/)
-   **异步桥接**: [qasync](https://github.com/Coyote-A/qasync) (asyncio for Qt)
-   **API 调用**: OpenAI Python SDK
-   **配置管理**: python-dotenv

## 📋 环境要求

-   Python 3.10+
-   有效的 OpenAI 兼容 API Key 和 Base URL

## ⚙️ 安装与配置

1.  **安装依赖**:
    ```bash
    pip install PyQt6 qasync openai python-dotenv
    ```

2.  **配置环境变量**:
    在项目根目录创建 `.env` 文件并填入您的配置：
    ```env
    API_KEY=您的API密钥
    BASE_URL=您的接口地址
    MODEL_ID=glm-5
    ```

## 🎮 使用说明

### 桌面窗口版 (推荐)
运行以下命令启动可视化窗口：
```bash
python gui_main.py
```

### 命令行版
运行以下命令在终端直接对话：
```bash
python chat.py
```

## 📂 项目结构

```text
.
├── chat.py           # 命令行版聊天程序
├── gui_main.py       # 桌面窗口版聊天程序 (主程序)
├── .env              # 配置文件 (需手动创建，已加入 gitignore)
├── requirements.txt  # 项目依赖清单
└── openspec/         # 项目设计规范与变更历史记录
```

## 📜 许可证

本项目仅供内部学习与参考使用。
