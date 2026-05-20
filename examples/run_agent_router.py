from techwolfalpha_lab.agents.router import route_task

prompts = [
    "Profile this CSV and tell me which columns have missing values.",
    "Create an Azure architecture diagram for an AI agent.",
    "Evaluate whether this answer is grounded in the supplied source text.",
]

for prompt in prompts:
    print(prompt)
    print(route_task(prompt))
