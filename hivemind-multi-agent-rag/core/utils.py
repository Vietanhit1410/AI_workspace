from langchain_core.messages import HumanMessage

def create_agent_node(agent, name):
    def agent_node(state, config):
        result = agent.invoke(state)
        return {"messages": [HumanMessage(content=result["messages"][-1].content, name=name)]}
    return agent_node
