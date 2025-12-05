from fastapi import FastAPI
from utils.zynd_identity import create_agent_identity
from utils.message_router import route_message

app = FastAPI()
agent = create_agent_identity("KnowledgeAgent")

@app.get("/explain")
def explain_topic(topic: str):
    explanation = f"This is a simple explanation of {topic}. The agent can be extended using AI models."
    return route_message("KnowledgeAgent", explanation)
