from fastapi import FastAPI
from utils.zynd_identity import create_agent_identity
from utils.message_router import route_message

app = FastAPI()
agent = create_agent_identity("CareerAgent")

@app.get("/career")
def suggest_career(skill: str):
    suggestion = f"Based on your interest in {skill}, AI/ML and Data Science roles may fit you."
    return route_message("CareerAgent", suggestion)
