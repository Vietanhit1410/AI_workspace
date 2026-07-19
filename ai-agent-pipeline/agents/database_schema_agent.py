# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file, read_md, read_json

database_schema_agent = StrictAgent(
    ChatOllama(model="mistral-nemo:12b", num_predict=-1, num_ctx=4096, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_02a_data_engineer.txt"),
    {}
)
user_msg_2a = f"""
    ĐÂY LÀ DỮ LIỆU ĐẦU VÀO CỦA DỰ ÁN:
    
    === PHẦN 1: REQUIREMENTS (JSON) ===
    {str(read_json("outputs/step_00_requirements.json"))}
    
    === PHẦN 2: HIGH LEVEL DESIGN (MD) ===
    {read_md("outputs/step_01_high_level_design.md")}
    Hãy dựa vào 2 tài liệu trên để thiết kế Database Schema.
    """
