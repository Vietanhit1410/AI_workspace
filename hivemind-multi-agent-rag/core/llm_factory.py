import os

from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq


# Nếu dùng Ollama thì bỏ comment dòng dưới
# from langchain_community.chat_models import ChatOllama

def get_llm(provider=None, model_name=None, temperature=0):
    """
    Hàm trả về LLM dựa trên cấu hình.
    Ưu tiên tham số truyền vào, nếu không có thì lấy từ biến môi trường .env
    """

    # Lấy cấu hình mặc định từ .env nếu không truyền tham số
    provider = provider or os.getenv("DEFAULT_PROVIDER", "openai").lower()
    model_name = model_name or os.getenv("DEFAULT_MODEL", "gpt-4o")


    print(f"🔌 Đang khởi tạo LLM: [{provider}] - Model: {model_name}")

    if provider == "openai":
        return ChatOpenAI(temperature=temperature)

    elif provider == "groq":
        return ChatGroq(temperature=temperature)

    elif provider == "ollama":
        # Ollama cần chạy server ở port 11434
        return ChatOllama(model=model_name, temperature=temperature)

    else:
        raise ValueError(f"❌ Không hỗ trợ provider: {provider}")