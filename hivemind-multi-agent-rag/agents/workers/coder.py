from langchain_core.messages import HumanMessage
from core.llm_factory import get_llm
from core.script.prompt_loader import PROMPTS
from memory.vector_store.memory_store import search_memory

llm = get_llm()


def coder_node(state):
    print("\n--> 👨‍💻 Coder: Đang nhận lệnh...")

    # 1. Tìm tin nhắn gốc của User
    user_query = None
    for msg in reversed(state["messages"]):
        if isinstance(msg, HumanMessage) and (
                msg.name is None or msg.name not in ["Coder", "Researcher", "Supervisor"]):
            user_query = msg.content
            break
    if not user_query: user_query = state["messages"][-1].content

    print(f"--> 🎯 Mục tiêu: {user_query}")

    # 2. KIỂM TRA NHANH (Bảo vệ): Nếu thấy từ khóa tâm linh mà không có chữ 'code'
    keywords_ban = ["bói", "tử vi", "phong thủy", "vận mệnh", "tương lai", "năm 2026", "tình duyên"]
    is_coding_request = any(k in user_query.lower() for k in ["code", "lập trình", "python", "script", "hàm"])

    if any(k in user_query.lower() for k in keywords_ban) and not is_coding_request:
        print("--> ❌ Coder: Từ chối nhiệm vụ phi kỹ thuật.")
        return {"messages": [HumanMessage(
            content="YÊU CẦU CHUYỂN HƯỚNG: Tôi chỉ là Coder, không biết bói toán. Supervisor hãy chuyển ngay sang Researcher để tra cứu vận mệnh!",
            name="Coder"
        )]}

    # 3. Nếu đúng là code thì làm bình thường (RAG + Code)
    context_data = search_memory(user_query, k=3)
    full_prompt = f"""
    {PROMPTS.get('coder_agent', 'Bạn là Coder.')}
    CONTEXT: {context_data}
    USER REQUEST: {user_query}
    """
    response = llm.invoke(full_prompt)

    return {"messages": [HumanMessage(content=response.content, name="Coder")]}