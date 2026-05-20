from techwolfalpha_lab.rag.retriever import Document, retrieve


def test_retrieve_returns_best_matching_document() -> None:
    documents = [
        Document("1", "Data", "Data quality profiling and validation"),
        Document("2", "Architecture", "Cloud network and identity design"),
    ]

    results = retrieve("data validation", documents)

    assert results[0].document.doc_id == "1"
    assert "data" in results[0].matched_terms
