# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file, read_json, read_md

test_planner_agent = StrictAgent(
    ChatOllama(model="phi3.5:3.8b-mini-instruct-q5_K_M", num_predict=-1, num_ctx=4096, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_04_qa_engineer.txt"),
    {}
)
user_msg_4 = f"""
    VIẾT TEST CASE CHO HỆ THỐNG:
    --- REQ ---\n{str(read_json("outputs/step_00_requirements.json"))}
    --- LOGIC ---\n{read_md("outputs/step_02c_business_logic.md")}
    """
