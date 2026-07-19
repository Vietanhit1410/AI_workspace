from langchain_core.messages import HumanMessage

def iot_node(state):
    print("--> IoT Specialist đang kiểm tra thiết bị...")
    return {"messages": [HumanMessage(content="Đèn phòng khách đã được bật.", name="IoT_Specialist")]}
