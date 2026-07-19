from langchain_community.tools import TavilySearchResults
from langchain_core.messages import HumanMessage
from core.llm_factory import get_llm
from core.script.prompt_loader import PROMPTS
from memory.vector_store.memory_store import save_to_memory

llm = get_llm()

# Search tool
search_tool = TavilySearchResults(
    max_results=3,
    include_raw_content=True
)


def researcher_node(state):
    print("\n--> 🕵️ Researcher (Tavily): Đang phân tích yêu cầu...")

    # --- LOGIC MỚI: TÌM ĐÚNG CHỦ NHÂN ---
    user_query = None

    # Lội ngược dòng từ tin nhắn mới nhất về cũ nhất
    for msg in reversed(state["messages"]):
        # Chỉ lấy tin nhắn là HumanMessage VÀ KHÔNG CÓ TÊN (hoặc tên không phải là Agent)
        # Tin nhắn của User thường có name=None hoặc name="user"
        if isinstance(msg, HumanMessage) and (
                msg.name is None or msg.name not in ["Coder", "Researcher", "Supervisor"]):
            user_query = msg.content
            break

    # Fallback: Nếu không tìm thấy thì lấy cái cuối cùng (hiếm khi xảy ra)
    if not user_query:
        user_query = state["messages"][-1].content
    # ------------------------------------

    print(f"--> 🔍 Từ khóa tìm kiếm GỐC: {user_query}")

    # BƯỚC 1: TÌM KIẾM
    try:
        search_results = search_tool.invoke(user_query)

        raw_content = ""
        for item in search_results:
            raw_content += f"\n--- Nguồn: {item['url']} ---\nNội dung: {item['content']}\n"

    except Exception as e:
        return {"messages": [HumanMessage(content=f"Lỗi tìm kiếm: {str(e)}", name="Researcher")]}

    print(f"--> 🕵️ Đã thu thập dữ liệu. Đang tổng hợp...")

    # BƯỚC 2: TÓM TẮT
    summary_prompt = f"""
    {PROMPTS.get('research_agent', 'Bạn là trợ lý nghiên cứu.')}

    CÂU HỎI GỐC CỦA USER: "{user_query}"

    DỮ LIỆU TÌM ĐƯỢC:
    {raw_content}

    YÊU CẦU: 
    Hãy tổng hợp thông tin trên để trả lời CÂU HỎI GỐC. 
    Nếu câu hỏi về Tâm linh/Phong thủy: Hãy giải thích các khái niệm tìm được.
    """

    clean_info = llm.invoke(summary_prompt).content

    # BƯỚC 3: LƯU DB
    save_msg = save_to_memory(clean_info, source="tavily_search")
    print(f"--> {save_msg}")

    final_response = f"Kết quả nghiên cứu:\n{clean_info}\n\n(Đã lưu vào bộ nhớ hệ thống)"

    return {"messages": [HumanMessage(content=final_response, name="Researcher")]}