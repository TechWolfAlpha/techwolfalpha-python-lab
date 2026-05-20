from techwolfalpha_lab.agents.router import Route, route_task


def test_route_task_detects_architecture_prompt() -> None:
    task = route_task("Build an Azure AI architecture diagram with risk controls")

    assert task.route == Route.ARCHITECTURE
    assert task.confidence > 0.5
