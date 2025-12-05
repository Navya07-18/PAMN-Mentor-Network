from fastapi import FastAPI
from utils.zynd_identity import create_agent_identity
from utils.message_router import route_message

app = FastAPI()
agent = create_agent_identity("WellnessAgent")

@app.get("/support")
def give_support():
    msg = "You're doing great! Stay consistent, trust the learning process."
    return route_message("WellnessAgent", msg)
