import chromadb


client = chromadb.Client()

collection = client.get_or_create_collection(
    name="pdf_documents"
)


def add_chunks(chunks, embeddings):

    for index, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

        collection.add(
            ids=[str(index)],
            documents=[chunk],
            embeddings=[embedding]
        )


def search_similar(query_embedding, top_k=3):

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]