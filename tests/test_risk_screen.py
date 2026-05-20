from techwolfalpha_lab.architecture.risk_screen import AISolutionIntake, RiskLevel, assess_ai_solution


def test_assess_ai_solution_flags_high_risk_systems() -> None:
    intake = AISolutionIntake(
        name="Automated action agent",
        uses_sensitive_data=True,
        external_user_access=True,
        automates_decisions=True,
        requires_human_review=False,
        writes_to_production_systems=True,
    )

    assessment = assess_ai_solution(intake)

    assert assessment.level == RiskLevel.HIGH
    assert assessment.score >= 7
