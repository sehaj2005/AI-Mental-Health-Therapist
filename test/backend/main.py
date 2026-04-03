from fastapi import FastAPI
from pydantic import BaseModel
import asyncio

# Absolute import (fixed)
from .ai_agent import graph, SYSTEM_PROMPT

app = FastAPI()
#uvicorn test.backend.main:app --reload

class Query(BaseModel):
    message: str

def parse_stream(stream):
    """Safely parse stream from LangGraph agent."""
    final_response = None
    tool_called_name = None

    for update in stream:
        agent_msgs = update.get("agent", {}).get("messages", [])
        for msg in agent_msgs:
            if getattr(msg, "content", None):
                final_response = msg.content

        tool_msgs = update.get("tools", {}).get("messages", [])
        for msg in tool_msgs:
            tool_called_name = getattr(msg, "name", None)

    if final_response is None:
        final_response = "Sorry, I could not generate a response."
    if tool_called_name is None:
        tool_called_name = "None"

    return final_response, tool_called_name

@app.post("/chat")
async def ask(query: Query):
    try:
        inputs = {
            "messages": [
                ("system", SYSTEM_PROMPT),
                ("user", query.message)
            ]
        }

        def run_stream():
            stream = graph.stream(inputs, stream_mode="updates")
            return list(stream)

        updates = await asyncio.to_thread(run_stream)
        final_response, tool_called_name = parse_stream(updates)
        return {"response": final_response, "tool_called": tool_called_name}

    except Exception as e:
        return {"response": f"Error: {e}", "tool_called": "None"}
