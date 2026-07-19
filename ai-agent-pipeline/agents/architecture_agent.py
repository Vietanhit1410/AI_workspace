# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file

architecture_agent = StrictAgent(
    ChatOllama(model="qwen2.5:7b", num_predict=-1, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_01_architect.txt"),
    {}
)
