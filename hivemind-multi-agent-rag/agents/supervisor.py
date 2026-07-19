from typing import Literal
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from core.llm_factory import get_llm
from core.script.prompt_loader import PROMPTS


# --- Schema ---
class RouteResponse(BaseModel):
    next: Literal["Researcher", "Coder", "IoT_Specialist", "FINISH"]


# --- Setup LLM ---
llm = get_llm()

system_prompt = PROMPTS.get('mother_agent', "Bạn là Supervisor.")

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("placeholder", "{messages}"),
    ("system", "Ai sẽ hành động tiếp theo? Chọn: Researcher, Coder, IoT_Specialist, hoặc FINISH.")
])


# --- Chain ---
def supervisor_chain(state):
    # --- LOGIC CẮT VÒNG LẶP (HARD RULES) ---
    # Lấy tin nhắn cuối cùng
    last_msg = state["messages"][-1]

    # 1. Nếu Researcher vừa trả lời -> Chắc chắn là xong việc -> FINISH luôn
    if last_msg.name == "Researcher":
        print("🛑 [Supervisor Logic]: Researcher đã xong -> FINISH.")
        return {"next": "FINISH"}

    # 2. Nếu Coder vừa từ chối (có chữ SAI_NGUOI hoặc CHUYỂN HƯỚNG) -> Buộc sang Researcher
    if last_msg.name == "Coder" and "CHUYỂN HƯỚNG" in last_msg.content:
        print("🔀 [Supervisor Logic]: Coder yêu cầu chuyển -> Researcher.")
        return {"next": "Researcher"}
    # ---------------------------------------

    # Nếu không rơi vào 2 trường hợp trên thì mới để AI suy nghĩ
    structured_llm = llm.with_structured_output(RouteResponse)
    chain = prompt | structured_llm
    result = chain.invoke(state)
    return {"next": result.next}