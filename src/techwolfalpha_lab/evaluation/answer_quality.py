from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AnswerQualityScore:
    groundedness: float
    completeness: float
    clarity: float

    @property
    def overall(self) -> float:
        return round((self.groundedness + self.completeness + self.clarity) / 3, 2)


def score_answer(answer: str, context: str, required_terms: list[str]) -> AnswerQualityScore:
    if not answer.strip():
        return AnswerQualityScore(groundedness=0.0, completeness=0.0, clarity=0.0)

    answer_lower = answer.lower()
    context_lower = context.lower()
    terms_lower = [term.lower() for term in required_terms]

    grounded_hits = sum(1 for term in terms_lower if term in answer_lower and term in context_lower)
    completeness_hits = sum(1 for term in terms_lower if term in answer_lower)

    groundedness = grounded_hits / len(terms_lower) if terms_lower else 1.0
    completeness = completeness_hits / len(terms_lower) if terms_lower else 1.0
    clarity = 1.0 if 20 <= len(answer.split()) <= 250 else 0.6

    return AnswerQualityScore(
        groundedness=round(groundedness, 2),
        completeness=round(completeness, 2),
        clarity=clarity,
    )
