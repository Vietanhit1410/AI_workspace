import chainlit as cl
from core.graph import app
from langchain_core.messages import HumanMessage

@cl.on_chat_start
async def start():
    cl.user_session.set("graph", app)
    await cl.Message(content="Chào bạn, tôi là Supervisor AI. Bạn cần giúp gì?").send()

@cl.on_message
async def main(message: cl.Message):
    graph = cl.user_session.get("graph")
    inputs = {"messages": [HumanMessage(content=message.content)]}

    msg = cl.Message(content="")

    # Streaming phản hồi từ Graph
    async for event in graph.astream_events(inputs, version="v1"):
        kind = event["event"]
        if kind == "on_chat_model_stream":
            content = event["data"]["chunk"].content
            if content:
                await msg.stream_token(content)

    await msg.send()
