from fastapi import FastAPI
from utils.zynd_identity import create_agent_identity
from utils.message_router import route_message

app = FastAPI()
agent = create_agent_identity("ProductivityAgent")

@app.get("/plan")
def create_study_plan(days: int):
    plan = f"Your {days}-day study plan: Day 1 - Basics, Day 2 - Practice, Day 3 - Revision."
    return route_message("ProductivityAgent", plan)
