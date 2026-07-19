# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file, read_md, read_json

risk_auditor_agent = StrictAgent(
    ChatOllama(model="phi3.5:3.8b-mini-instruct-q5_K_M", num_predict=-1, num_ctx=4096, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_03_risk_auditor.txt"),
    {}
)
user_msg_3 = f"""
    HÃY TÌM LỖI TRONG THIẾT KẾ NÀY:
    --- HLD ---\n{read_md("outputs/step_01_high_level_design.md")}
    --- DB ---\n{read_md("outputs/step_02a_database_schema.md")}
    --- API ---\n{read_md("outputs/step_02b_api_specification.md")}
    """