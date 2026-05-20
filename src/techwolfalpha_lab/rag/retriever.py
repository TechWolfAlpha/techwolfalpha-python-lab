from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str


@dataclass(frozen=True)
class RetrievalResult:
    document: Document
    score: float
    matched_terms: list[str]


def tokenize(text: str) -> set[str]:
    return {token.lower() for token in re.findall(r"[A-Za-z0-9_]+", text) if len(token) > 2}


def retrieve(query: str, documents: list[Document], limit: int = 3) -> list[RetrievalResult]:
    query_terms = tokenize(query)
    if not query_terms:
        return []

    results: list[RetrievalResult] = []
    for document in documents:
        doc_terms = tokenize(f"{document.title} {document.text}")
        matched = sorted(query_terms.intersection(doc_terms))
        if matched:
            score = len(matched) / len(query_terms)
            results.append(RetrievalResult(document=document, score=round(score, 4), matched_terms=matched))

    return sorted(results, key=lambda result: result.score, reverse=True)[:limit]
