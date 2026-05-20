from techwolfalpha_lab.architecture.risk_screen import AISolutionIntake, assess_ai_solution
from techwolfalpha_lab.architecture.mermaid import (
    ArchitectureComponent,
    ArchitectureEdge,
    build_mermaid_diagram,
)

intake = AISolutionIntake(
    name="Enterprise knowledge assistant",
    uses_sensitive_data=True,
    external_user_access=False,
    automates_decisions=False,
    requires_human_review=True,
    writes_to_production_systems=False,
)

assessment = assess_ai_solution(intake)
print(assessment)

components = [
    ArchitectureComponent("U", "User"),
    ArchitectureComponent("API", "API Layer"),
    ArchitectureComponent("R", "Retriever"),
    ArchitectureComponent("K", "Knowledge Store"),
    ArchitectureComponent("M", "Model Gateway"),
]
edges = [
    ArchitectureEdge("U", "API", "request"),
    ArchitectureEdge("API", "R", "search"),
    ArchitectureEdge("R", "K", "grounding"),
    ArchitectureEdge("API", "M", "generate"),
]

print(build_mermaid_diagram(components, edges))
