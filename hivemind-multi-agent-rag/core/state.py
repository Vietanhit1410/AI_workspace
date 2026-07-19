from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
import operator

# Định nghĩa trạng thái chung của toàn bộ Graph
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    next: str  # Dùng để Supervisor quyết định bước tiếp theo
