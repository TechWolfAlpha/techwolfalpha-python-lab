# TechWolfAlpha Python Lab

A portfolio style Python repository by Quinn, also known as TechWolfAlpha, showing practical Python patterns for enterprise AI engineering, data quality, retrieval grounded systems, agent orchestration, model evaluation, and architecture automation.

This repo is designed to demonstrate how Python can be used to turn AI architecture ideas into testable, reusable, and production aware components.

## What this repo demonstrates

* Clean Python package structure
* Typed functions and dataclasses
* Data validation and profiling
* Lightweight retrieval augmented generation patterns
* Rule based AI risk screening
* Agent style task routing
* Evaluation utilities for generated answers
* Mermaid architecture diagram generation
* Pytest based testing
* GitHub Actions workflow for automated checks

## Project structure

```text
techwolfalpha_python_lab/
  src/techwolfalpha_lab/
    agents/
    architecture/
    data/
    evaluation/
    rag/
    utils/
  examples/
  notebooks/
  tests/
  .github/workflows/
```

## Install locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .[dev]
```

## Run examples

```bash
python examples/run_data_profile.py
python examples/run_architecture_screen.py
python examples/run_rag_demo.py
python examples/run_agent_router.py
```

## Run tests

```bash
pytest
```

## Sample use cases

### Data quality profiling

Use Python to inspect tabular operational data and return a structured profile with row counts, missing values, duplicate rows, and column level statistics.

### Retrieval grounded answer support

Use a lightweight in memory retrieval pattern to rank documents by keyword overlap and return source grounded context for downstream LLM prompts.

### AI risk screening

Use simple deterministic rules to classify an AI solution idea as low, medium, or high risk based on data sensitivity, automation level, external exposure, and decision impact.

### Architecture generation

Generate Mermaid architecture diagrams from Python objects so proposed AI systems can be reviewed, versioned, and shared.

## Notes

This repo avoids proprietary code, private client material, and employer specific implementations. It is built as a public portfolio sample to demonstrate engineering style, architectural thinking, and responsible AI design patterns.
