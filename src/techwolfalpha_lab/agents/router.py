from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Route(StrEnum):
    DATA = "data"
    ARCHITECTURE = "architecture"
    RAG = "rag"
    EVALUATION = "evaluation"
    GENERAL = "general"


@dataclass(frozen=True)
class RoutedTask:
    route: Route
    confidence: float
    reason: str


def route_task(prompt: str) -> RoutedTask:
    text = prompt.lower()
    keyword_map = {
        Route.DATA: {"csv", "data", "quality", "missing", "profile"},
        Route.ARCHITECTURE: {"architecture", "diagram", "cloud", "azure", "aws", "risk"},
        Route.RAG: {"retrieve", "rag", "source", "grounded", "document"},
        Route.EVALUATION: {"evaluate", "score", "quality", "test", "accuracy"},
    }

    best_route = Route.GENERAL
    best_hits = 0
    for route, keywords in keyword_map.items():
        hits = sum(1 for keyword in keywords if keyword in text)
        if hits > best_hits:
            best_hits = hits
            best_route = route

    confidence = min(0.95, 0.35 + (best_hits * 0.2)) if best_hits else 0.25
    reason = f"Matched {best_hits} route indicator terms." if best_hits else "No strong route match."
    return RoutedTask(route=best_route, confidence=round(confidence, 2), reason=reason)
