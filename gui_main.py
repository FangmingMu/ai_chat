import os
import asyncio
import flet as ft
from openai import AsyncOpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 配置从环境变量获取
API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_ID = os.getenv("MODEL_ID", "glm-5")

class Message:
    def __init__(self, user: str, text: str, message_type: str):
        self.user = user
        self.text = text
        self.message_type = message_type

class ChatMessage(ft.Column):
    def __init__(self, message: Message):
        super().__init__()
        self.vertical_alignment = ft.CrossAxisAlignment.START
        self.controls = [
            ft.Text(message.user, size=12, weight="bold", color=ft.Colors.BLUE_GREY_700),
            ft.Container(
                content=ft.Markdown(
                    message.text,
                    selectable=True,
                    extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
                ),
                bgcolor=ft.Colors.BLUE_50 if message.message_type == "user" else ft.Colors.GREY_100,
                border_radius=ft.border_radius.all(10),
                padding=ft.padding.all(10),
            ),
        ]
        if message.message_type == "user":
            self.horizontal_alignment = ft.CrossAxisAlignment.END
            self.controls[0].color = ft.Colors.BLUE_700
            self.controls[1].bgcolor = ft.Colors.BLUE_50
        else:
            self.horizontal_alignment = ft.CrossAxisAlignment.START
            self.controls[0].color = ft.Colors.GREEN_700
            self.controls[1].bgcolor = ft.Colors.GREY_200

async def main(page: ft.Page):
    page.title = f"AI 聊天助手 - {MODEL_ID}"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 600
    page.window.height = 800
    
    if not API_KEY or not BASE_URL:
        page.add(ft.Text("错误: 请确保 .env 文件中配置了 API_KEY 和 BASE_URL", color="red"))
        return

    client = AsyncOpenAI(api_key=API_KEY, base_url=BASE_URL)
    messages_history = []

    chat_view = ft.ListView(
        expand=True,
        spacing=10,
        auto_scroll=True,
    )

    async def on_message_submit(e):
        if not new_message.value:
            return
        text = new_message.value
        new_message.value = ""
        new_message.focus()
        page.update()
        await send_message(text)

    async def send_message(text: str):
        # 用户消息
        user_msg = Message("You", text, "user")
        chat_view.controls.append(ChatMessage(user_msg))
        messages_history.append({"role": "user", "content": text})
        page.update()

        # AI 消息占位
        ai_msg_container = ChatMessage(Message(f"AI ({MODEL_ID})", "", "assistant"))
        chat_view.controls.append(ai_msg_container)
        page.update()

        # 获取 Markdown 控件引用以动态更新
        ai_text_control = ai_msg_container.controls[1].content
        
        try:
            full_reply = ""
            response = await client.chat.completions.create(
                model=MODEL_ID,
                messages=messages_history,
                stream=True
            )

            async for chunk in response:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_reply += content
                    ai_text_control.value = full_reply
                    page.update()
            
            messages_history.append({"role": "assistant", "content": full_reply})
        except Exception as ex:
            ai_text_control.value = f"发生错误: {ex}"
            page.update()

    new_message = ft.TextField(
        hint_text="输入消息...",
        expand=True,
        on_submit=on_message_submit,
        shift_enter=True,
    )

    page.add(
        ft.Container(
            content=chat_view,
            border=ft.border.all(1, ft.Colors.OUTLINE),
            border_radius=5,
            padding=10,
            expand=True,
        ),
        ft.Row(
            controls=[
                new_message,
                ft.IconButton(
                    icon=ft.Icons.SEND_ROUNDED,
                    tooltip="发送",
                    on_click=on_message_submit,
                ),
            ]
        ),
    )

if __name__ == "__main__":
    ft.app(target=main)
