from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ArchitectureComponent:
    key: str
    label: str


@dataclass(frozen=True)
class ArchitectureEdge:
    source: str
    target: str
    label: str | None = None


def build_mermaid_diagram(
    components: list[ArchitectureComponent], edges: list[ArchitectureEdge]
) -> str:
    lines = ["flowchart LR"]
    for component in components:
        lines.append(f'    {component.key}["{component.label}"]')
    for edge in edges:
        connector = f"-- {edge.label} -->" if edge.label else "-->"
        lines.append(f"    {edge.source} {connector} {edge.target}")
    return "\n".join(lines)
