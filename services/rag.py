from services.embeddings import create_embedding
from services.vector_store import search_similar
from services.gemini import ask_gemini


def answer_question(question):

    # Convert question into vector
    question_embedding = create_embedding(question)

    # Find relevant PDF chunks
    relevant_chunks = search_similar(
        question_embedding
    )

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
Use the following document context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    return ask_gemini(prompt)