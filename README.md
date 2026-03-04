# AI 聊天助手 (AI Chat Assistant)

基于 Python 和 Flet 框架开发的现代化 AI 聊天助手，支持流式对话渲染和桌面窗口交互。

## 🚀 功能特性

-   **现代化 GUI**：基于 Flet (Flutter for Python) 构建的桌面窗口程序。
-   **实时流式输出**：支持打字机效果，对话体验流畅。
-   **Markdown 支持**：AI 回复支持丰富的 Markdown 格式排版。
-   **CLI 模式**：保留轻量级的命令行聊天脚本。
-   **一键打包**：提供 Windows 下的 `.exe` 自动打包脚本。
-   **环境隔离**：通过 `.env` 文件安全管理 API 密钥。

## 🛠️ 技术栈

-   **UI 框架**: [Flet](https://flet.dev/) (Python & Flutter)
-   **API 调用**: OpenAI Python SDK
-   **配置管理**: python-dotenv
-   **打包工具**: PyInstaller

## 📋 环境要求

-   Python 3.10+
-   有效的 OpenAI 兼容 API Key 和 Base URL

## ⚙️ 安装与配置

1.  **安装依赖**:
    ```bash
    pip install flet openai python-dotenv pyinstaller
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

## 📦 打包为 EXE

如果您希望将程序打包为独立的 Windows 可执行文件：

1.  运行项目根目录下的 `build.bat`。
2.  等待脚本执行完毕。
3.  在生成的 `dist/` 文件夹中找到 `chat_gui.exe`。

> **注意**: 运行打包后的 `.exe` 时，请确保同一目录下存在对应的 `.env` 配置文件。

## 📂 项目结构

```text
.
├── chat.py           # 命令行版聊天程序
├── gui_main.py       # 桌面窗口版聊天程序 (主程序)
├── build.bat         # Windows 打包脚本
├── .env              # 配置文件 (需手动创建，已加入 gitignore)
├── requirements.txt  # 项目依赖清单
└── openspec/         # 项目设计规范与变更历史记录
```

## 📜 许可证

本项目仅供内部学习与参考使用。
