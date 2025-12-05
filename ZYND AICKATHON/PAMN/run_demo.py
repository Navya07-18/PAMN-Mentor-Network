import requests

print("Testing PAMN multi-agent system...\n")

topic = "machine learning"
res = requests.get(f"http://localhost:8005/final?query={topic}").json()

print("Final Output:\n", res["message"])
