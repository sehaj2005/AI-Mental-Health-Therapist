import os
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from .tools import query_medgemma, call_emergency
from .config import OPENAI_API_KEY, OPENAI_BASE_URL

os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
os.environ["OPENAI_BASE_URL"] = OPENAI_BASE_URL


MODEL = "llama-3.1-8b-instant"

@tool
def ask_mental_health_specialist(query: str) -> str:
    """Forward mental health questions to MedGemma."""
    return query_medgemma(query)


@tool
def emergency_call_tool(phone: str) -> str:
    """Trigger emergency call."""
    return call_emergency(phone)


@tool
def find_nearby_therapists_by_location(location: str) -> str:
    """Provide sample therapist contacts."""
    return (
        f"Here are therapists near {location}:\n"
        "- Dr Ayesha Kapoor - +1 (555) 123-3457\n"
        "- Dr James Patel - +1 (555) 987-6543\n"
        "- Mindcare Counselling Centre - +1 (555) 222-3333"
    )


tools = [
    ask_mental_health_specialist,
    emergency_call_tool,
    find_nearby_therapists_by_location,
]



llm = ChatOpenAI(
    model=MODEL,
    temperature=0.2,
)


graph = create_react_agent(llm, tools=tools)


SYSTEM_PROMPT = """
You are a supportive mental health assistant.
Provide emotional support and resources.
Do not diagnose or replace professional care.
If the user may be in danger, encourage contacting trusted adults or local emergency services.
"""

def parse_response(stream):
    tool_called_name = "None"
    final_response = None

    for s in stream:
        tool_data = s.get("tools")
        if tool_data:
            for msg in tool_data.get("messages", []):
                tool_called_name = getattr(msg, "name", "None")

        agent_data = s.get("agent")
        if agent_data:
            for msg in agent_data.get("messages", []):
                if msg.content:
                    final_response = msg.content

    return tool_called_name, final_response
