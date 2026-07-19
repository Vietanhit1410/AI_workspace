# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file, read_md, read_json

business_logic_agent = StrictAgent(
    ChatOllama(model="qwen2.5:7b", num_predict=-1, num_ctx=4096, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_02c_logic_mapper.txt"),
    {}
)
user_msg_2c = f"""
    HÃY VIẾT PSEUDO-CODE CHO CÁC BUSINESS RULES SAU:

    === NGUỒN 1: DANH SÁCH LUẬT (BUSINESS RULES) ===
    (Chú ý kỹ các mục BR-xxx trong file này)
    {str(read_json("outputs/step_00_requirements.json"))}

    === NGUỒN 2: CÁC CỔNG GIAO TIẾP (API) ===
    (Xác định rule nào thì chặn ở cổng nào)
    {read_md("outputs/step_02b_api_specification.md")}
    
    Yêu cầu: Viết code giả (Pseudo-code) dễ hiểu, chú thích
    rõ ràng input/output của logic.
    """
