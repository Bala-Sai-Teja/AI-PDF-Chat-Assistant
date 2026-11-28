from services.pdf_reader import extract_text_from_pdf
from services.text_splitter import split_text
from services.embeddings import create_embeddings
from services.vector_store import add_chunks


def process_pdf(pdf_file):

    # Extract text
    text = extract_text_from_pdf(pdf_file)

    # Split into chunks
    chunks = split_text(text)

    # Create embeddings
    embeddings = create_embeddings(chunks)

    # Store in vector database
    add_chunks(chunks, embeddings)

    return len(chunks)