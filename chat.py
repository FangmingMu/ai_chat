import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 配置从环境变量获取
API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL_ID = os.getenv("MODEL_ID", "glm-5")

def main():
    if not API_KEY or not BASE_URL:
        print("错误: 请确保环境变量 API_KEY 和 BASE_URL 已在 .env 文件中设置。")
        sys.exit(1)

    # 初始化 OpenAI 客户端
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    print(f"--- 欢迎使用 AI 聊天助手 (模型: {MODEL_ID}) ---")
    print("输入 'exit' 或 'quit' 退出，输入 'clear' 清空会话历史。")
    print("-" * 40)

    messages = []

    while True:
        try:
            user_input = input("\nUser: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["exit", "quit"]:
                print("再见！")
                break
            
            if user_input.lower() == "clear":
                messages = []
                print("会话历史已清空。")
                continue

            # 添加用户消息到历史记录
            messages.append({"role": "user", "content": user_input})

            print("AI: ", end="", flush=True)
            
            # 调用流式输出接口
            response = client.chat.completions.create(
                model=MODEL_ID,
                messages=messages,
                stream=True
            )

            full_reply = ""
            for chunk in response:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    full_reply += content
            
            print() # 换行
            
            # 添加 AI 回复到历史记录
            messages.append({"role": "assistant", "content": full_reply})

        except KeyboardInterrupt:
            print("\n检测到中断，正在退出...")
            break
        except Exception as e:
            print(f"\n发生错误: {e}")

if __name__ == "__main__":
    main()
