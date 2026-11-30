from services.pdf_reader import extract_text_from_pdf
from services.text_splitter import split_text
from services.embeddings import create_embeddings
from services.vector_store import add_chunks
from services.vector_store import reset_collection


def process_pdf(pdf_file):

    #clear the previous collection before adding a new document
    reset_collection()

    # Extract text
    text = extract_text_from_pdf(pdf_file)

    # Split into chunks
    chunks = split_text(text)

    # Create embeddings
    embeddings = create_embeddings(chunks)

    # Store in vector database
    add_chunks(chunks, embeddings)


    return len(chunks)