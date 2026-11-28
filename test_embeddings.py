from services.embeddings import create_embeddings


chunks = [
    "Artificial intelligence is about machines.",
    "RAG retrieves information from documents."
]


vectors = create_embeddings(chunks)

print(len(vectors))
print(len(vectors[0]))