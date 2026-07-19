import re
from typing import Union, List

def estimate_tokens(text: str) -> int:
    # Ước lượng thô: chia text thành words và punctuation, cộng adjustment cho subwords
    tokens = re.findall(r'\w+|[^\w\s]', text)
    return len(tokens) + int(len(text) / 100)

class StrictAgent:
    def __init__(
        self,
        llm,
        system_prompt,
        templates: dict | None = None,   # {"design": "...", "schema": "..."}
    ):
        self.llm = llm
        self.system_prompt = system_prompt
        self.templates = templates or {}

    def run(self, user_input: Union[str, List[str]]):
        messages = [("system", self.system_prompt)]

        for name, content in self.templates.items():
            messages.append((
                "system",
                f"TEMPLATE [{name.upper()}] (READ-ONLY):\n{content}"
            ))

        # 🔑 Normalize input
        if isinstance(user_input, str):
            user_inputs = [user_input]
        else:
            user_inputs = user_input

        for inp in user_inputs:
            messages.append(("user", inp))

        input_text = '\n'.join([content for _, content in messages])
        input_tokens = estimate_tokens(input_text)
        print(f"Token input:{input_tokens}")
        response = self.llm.invoke(messages)

        output_text = response.content if isinstance(response.content, str) else str(response)
        output_tokens = estimate_tokens(output_text)
        total_tokens = input_tokens + output_tokens
        print(f"Token output:{output_tokens}\n"
              f"Token total: {total_tokens}")
        text = response.content if isinstance(response.content, str) else str(response)
        return text
