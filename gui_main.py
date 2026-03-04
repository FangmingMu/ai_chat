import os
import asyncio
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QScrollArea, QTextEdit, QPushButton, QLabel, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt, QEvent
from openai import AsyncOpenAI
from dotenv import load_dotenv
import qasync

# 加载环境变量
load_dotenv()

# 配置从环境变量获取
API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_ID = os.getenv("MODEL_ID", "glm-5")

# 标准简约配色
USER_COLOR = "#0078D4" # 标准 Windows 蓝
AI_COLOR = "#F3F3F3"   # 浅灰色
BG_COLOR = "#FFFFFF"   # 纯白背景
TEXT_COLOR = "#201F1E"

class MessageBubble(QWidget):
    def __init__(self, text, is_user=True):
        super().__init__()
        self.is_user = is_user
        self.text = text
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 5, 15, 5)
        main_layout.setSpacing(4)

        # 角色标签
        label_role = QLabel("You" if self.is_user else "AI")
        label_role.setStyleSheet(f"font-weight: bold; color: #666666; font-size: 11px;")
        
        # 气泡容器
        self.bubble_container = QFrame()
        self.bubble_layout = QVBoxLayout(self.bubble_container)
        # 减小垂直边距从 10 降为 6
        self.bubble_layout.setContentsMargins(12, 6, 12, 6)
        
        self.label = QLabel(self.text)
        self.label.setWordWrap(True)
        # 确保文本顶端对齐，避免下方出现多余空间
        self.label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.label.setStyleSheet(f"color: {TEXT_COLOR if not self.is_user else 'white'}; font-size: 14px; border: none; background: transparent;")
        
        self.bubble_layout.addWidget(self.label)
        
        bg = USER_COLOR if self.is_user else AI_COLOR
        self.bubble_container.setStyleSheet(f"background-color: {bg}; border-radius: 8px; border: none;")
        self.bubble_container.setMaximumWidth(500)

        if self.is_user:
            main_layout.addWidget(label_role, alignment=Qt.AlignmentFlag.AlignRight)
            main_layout.addWidget(self.bubble_container, alignment=Qt.AlignmentFlag.AlignRight)
        else:
            main_layout.addWidget(label_role, alignment=Qt.AlignmentFlag.AlignLeft)
            main_layout.addWidget(self.bubble_container, alignment=Qt.AlignmentFlag.AlignLeft)

    def update_text(self, text):
        # 核心：使用 rstrip() 移除模型输出末尾可能携带的换行符，防止产生“空行”
        self.text = text.rstrip()
        self.label.setText(self.text)
        self.bubble_container.adjustSize()
        self.adjustSize()

class ChatWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"AI Chat - {MODEL_ID}")
        self.resize(700, 850)
        self.setStyleSheet(f"background-color: {BG_COLOR};")
        
        self.client = AsyncOpenAI(api_key=API_KEY, base_url=BASE_URL)
        self.messages_history = []
        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout = QVBoxLayout(central_widget)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)

        # 顶部标题
        header = QLabel("AI Assistant")
        header.setFixedHeight(40)
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet("font-weight: bold; border-bottom: 1px solid #EEEEEE; color: #333333; background: white;")
        self.layout.addWidget(header)

        # 聊天区域
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("border: none;")
        
        self.chat_container = QWidget()
        self.chat_layout = QVBoxLayout(self.chat_container)
        self.chat_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.chat_layout.setContentsMargins(0, 10, 0, 10)
        self.chat_layout.setSpacing(10) # 间距减小
        
        self.scroll_area.setWidget(self.chat_container)
        self.layout.addWidget(self.scroll_area)

        # 底部输入区域 - 核心修正
        input_container = QWidget()
        input_container.setStyleSheet("border-top: 1px solid #DDDDDD; background-color: white;")
        input_layout = QHBoxLayout(input_container)
        # 上下边距设为 0，确保输入框贴着灰线和窗口最底端
        input_layout.setContentsMargins(10, 0, 10, 0)
        input_layout.setSpacing(10)
        input_container.setFixedHeight(60) # 容器总高度设为 60
        
        self.input_edit = QTextEdit()
        self.input_edit.setPlaceholderText("Type a message...")
        self.input_edit.setFixedHeight(45) # 输入框高度 45
        self.input_edit.setStyleSheet("""
            QTextEdit {
                border: 1px solid #E0E0E0;
                border-radius: 4px;
                padding: 8px;
                font-size: 13px;
                background-color: #FAFAFA;
            }
        """)
        self.input_edit.installEventFilter(self)
        
        self.send_btn = QPushButton("Send")
        self.send_btn.setFixedSize(70, 45) # 按钮高度与输入框一致
        self.send_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.send_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {USER_COLOR};
                color: white;
                border-radius: 4px;
                font-weight: bold;
                border: none;
            }}
            QPushButton:hover {{ background-color: #005A9E; }}
        """)
        self.send_btn.clicked.connect(self.handle_send)

        input_layout.addWidget(self.input_edit)
        input_layout.addWidget(self.send_btn)
        
        self.layout.addWidget(input_container)

    def eventFilter(self, obj, event):
        if obj is self.input_edit and event.type() == QEvent.Type.KeyPress:
            if event.key() == Qt.Key.Key_Return and not (event.modifiers() & Qt.KeyboardModifier.ShiftModifier):
                self.handle_send()
                return True
        return super().eventFilter(obj, event)

    def handle_send(self):
        text = self.input_edit.toPlainText().strip()
        if not text: return
        self.input_edit.clear()
        asyncio.create_task(self.send_message(text))

    async def send_message(self, text):
        user_bubble = MessageBubble(text, is_user=True)
        self.chat_layout.addWidget(user_bubble)
        self.messages_history.append({"role": "user", "content": text})
        self.scroll_to_bottom()
        
        ai_bubble = MessageBubble("...", is_user=False)
        self.chat_layout.addWidget(ai_bubble)
        self.scroll_to_bottom()
        
        try:
            response = await self.client.chat.completions.create(
                model=MODEL_ID, messages=self.messages_history, stream=True
            )
            full_reply = ""
            async for chunk in response:
                if chunk.choices and chunk.choices[0].delta.content:
                    full_reply += chunk.choices[0].delta.content
                    ai_bubble.update_text(full_reply)
                    self.scroll_to_bottom()
            self.messages_history.append({"role": "assistant", "content": full_reply})
        except Exception as ex:
            ai_bubble.update_text(f"Error: {ex}")
            self.scroll_to_bottom()

    def scroll_to_bottom(self):
        QApplication.processEvents()
        sb = self.scroll_area.verticalScrollBar()
        sb.setValue(sb.maximum())

def main():
    app = QApplication(sys.argv)
    loop = qasync.QEventLoop(app)
    asyncio.set_event_loop(loop)
    
    if not API_KEY or not BASE_URL:
        print("Error: API_KEY or BASE_URL missing in .env")
        sys.exit(1)

    window = ChatWindow()
    window.show()
    
    with loop:
        loop.run_forever()

if __name__ == "__main__":
    main()
