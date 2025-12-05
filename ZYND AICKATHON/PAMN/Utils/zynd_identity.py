from zyndai_agent import Agent

def create_agent_identity(name: str):
    agent = Agent(name=name)
    agent.generate_did()
    return agent
