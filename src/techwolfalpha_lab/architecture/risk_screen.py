from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True)
class AISolutionIntake:
    name: str
    uses_sensitive_data: bool
    external_user_access: bool
    automates_decisions: bool
    requires_human_review: bool
    writes_to_production_systems: bool


@dataclass(frozen=True)
class RiskAssessment:
    level: RiskLevel
    score: int
    rationale: list[str]


def assess_ai_solution(intake: AISolutionIntake) -> RiskAssessment:
    score = 0
    rationale: list[str] = []

    if intake.uses_sensitive_data:
        score += 3
        rationale.append("Uses sensitive or controlled data.")
    if intake.external_user_access:
        score += 2
        rationale.append("Exposes the system to external users.")
    if intake.automates_decisions:
        score += 3
        rationale.append("Automates decisions that may require oversight.")
    if not intake.requires_human_review:
        score += 2
        rationale.append("Does not include human review.")
    if intake.writes_to_production_systems:
        score += 3
        rationale.append("Can write to production systems.")

    if score >= 7:
        level = RiskLevel.HIGH
    elif score >= 3:
        level = RiskLevel.MEDIUM
    else:
        level = RiskLevel.LOW
        rationale.append("Limited exposure and limited automation risk.")

    return RiskAssessment(level=level, score=score, rationale=rationale)
