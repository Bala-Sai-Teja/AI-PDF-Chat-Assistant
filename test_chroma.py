from services.vector_store import collection


collection.add(
    ids=["1"],
    documents=["RAG combines retrieval with generation"],
    embeddings=[[0.1, 0.2, 0.3]]
)


result = collection.query(
    query_embeddings=[[0.1, 0.2, 0.3]],
    n_results=1
)

print(result["documents"])