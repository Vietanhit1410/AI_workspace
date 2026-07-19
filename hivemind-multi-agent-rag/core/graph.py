from langgraph.graph import StateGraph, END
from core.state import AgentState
from agents.supervisor import supervisor_chain
from agents.workers.researcher import researcher_node
from agents.workers.coder import coder_node
from agents.workers.iot import iot_node

# 1. Khởi tạo Graph
workflow = StateGraph(AgentState)

# 2. Thêm các Node (Các phòng ban)
workflow.add_node("Supervisor", supervisor_chain)
workflow.add_node("Researcher", researcher_node)
workflow.add_node("Coder", coder_node)
workflow.add_node("IoT_Specialist", iot_node)

# 3. Định nghĩa luồng đi (Edges)
# Luôn bắt đầu từ Supervisor
workflow.set_entry_point("Supervisor")

# Logic điều hướng của Supervisor
conditional_map = {
    "Researcher": "Researcher",
    "Coder": "Coder",
    "IoT_Specialist": "IoT_Specialist",
    "FINISH": END
}

workflow.add_conditional_edges("Supervisor", lambda x: x["next"], conditional_map)

# Sau khi worker làm xong, quay lại báo cáo cho Supervisor
workflow.add_edge("Researcher", "Supervisor")
workflow.add_edge("Coder", "Supervisor")
workflow.add_edge("IoT_Specialist", "Supervisor")

# 4. Compile
app = workflow.compile()
