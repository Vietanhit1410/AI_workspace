# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file, read_json, read_md

api_specification_agent = StrictAgent(
    ChatOllama(model="mistral-nemo:12b", num_predict=-1, num_ctx=4096, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_02b_api_designer.txt"),
    {}
)

user_msg_2b = f"""
    NHIỆM VỤ: VIẾT API SPECIFICATION.
    
    === INPUT 1: YÊU CẦU NGHIỆP VỤ (FEATURES) ===
    {str(read_json("outputs/step_00_requirements.json"))}


    === INPUT 2: CẤU TRÚC DATABASE (CHÂN LÝ) ===
    (Bạn bắt buộc phải dùng tên cột trong bảng này để
    làm tên trường Input/Output cho API)
    
    {read_md("outputs/step_02a_database_schema.md")}
    """
