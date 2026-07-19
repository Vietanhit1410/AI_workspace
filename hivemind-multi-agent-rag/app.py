from dotenv import load_dotenv

load_dotenv()  # Nạp biến môi trường ngay dòng đầu

import os
from langchain_core.messages import HumanMessage  # <--- THÊM DÒNG NÀY
from core.graph import app

if __name__ == "__main__":
    print("--- Bắt đầu Hệ thống Multi-Agent ---")
    user_input = input("Bạn cần giúp gì: ")

    # --- SỬA LẠI ĐOẠN NÀY ---
    # Thay vì dùng tuple [("user", user_input)], ta dùng HumanMessage
    initial_state = {"messages": [HumanMessage(content=user_input)]}

    # Chạy graph
    for event in app.stream(initial_state,config={"recursion_limit": 50}):

        for node_name, value in event.items():

            if "next" in value:
                print(f"\n🔔 [Supervisor]: Đã điều phối sang '{value['next']}'")

            elif "messages" in value:
                last_msg = value["messages"][-1]
                print(f"\n🤖 [{node_name}]: {last_msg.content}")

            else:
                print(f"\nLOG: {node_name} vừa chạy xong.")

    print("\n--- HOÀN THÀNH ---")