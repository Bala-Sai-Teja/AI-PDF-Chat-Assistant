import chromadb


client = chromadb.PersistentClient(
    path="chroma_db"
)


COLLECTION_NAME = "pdf_documents"


def get_collection():

    return client.get_or_create_collection(
        name=COLLECTION_NAME
    )


def reset_collection():

    collections = [
        collection.name
        for collection in client.list_collections()
    ]

    if COLLECTION_NAME in collections:
        client.delete_collection(
            name=COLLECTION_NAME
        )


def add_chunks(chunks, embeddings):

    collection = get_collection()

    for index, (chunk, embedding) in enumerate(
        zip(chunks, embeddings)
    ):

        collection.add(
            ids=[str(index)],
            documents=[chunk],
            embeddings=[embedding]
        )


def search_similar(query_embedding, top_k=3):

    collection = get_collection()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]

def debug_collection():

    collection = get_collection()

    print("Collection count:", collection.count())