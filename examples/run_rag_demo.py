from techwolfalpha_lab.rag.retriever import Document, retrieve

documents = [
    Document("1", "AI Governance", "Define model risk, logging, evaluation, and approval gates."),
    Document("2", "Cloud Architecture", "Use secure network boundaries, managed identity, and observability."),
    Document("3", "UX Research", "Collect stakeholder feedback and improve workflows."),
]

for result in retrieve("AI model evaluation governance", documents):
    print(result)
