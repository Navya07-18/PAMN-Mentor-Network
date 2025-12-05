import requests
from fastapi import FastAPI
from utils.zynd_identity import create_agent_identity
from utils.message_router import route_message

app = FastAPI()
agent = create_agent_identity("DecisionManager")

@app.get("/final")
def final_decision(query: str):
    knowledge = requests.get(f"http://localhost:8001/explain?topic={query}").json()
    career = requests.get(f"http://localhost:8002/career?skill={query}").json()
    
    final = f"Knowledge: {knowledge['message']} | Career Suggestion: {career['message']}"
    
    return route_message("DecisionManager", final)
