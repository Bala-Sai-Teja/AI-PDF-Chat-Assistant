import streamlit as st
from services.rag import answer_question
from services.pdf_reader import extract_text_from_pdf
from services.text_splitter import split_text
from services.ingestion import process_pdf


st.title("AI PDF Chat Assistant")


uploaded_file = st.file_uploader(
    "Upload a PDF",
    type="pdf"
)


if uploaded_file:

    st.success("PDF uploaded successfully!")

    # Store PDF content in vector database
    chunk_count = process_pdf(uploaded_file)

    st.success(
        f"PDF processed successfully. Stored {chunk_count} chunks."
    )

    # Debug display (temporary)
    pdf_text = extract_text_from_pdf(uploaded_file)

    chunks = split_text(pdf_text)

    st.subheader("Chunks Preview")

    st.write(f"Number of chunks: {len(chunks)}")

    st.write(chunks[0])

    st.subheader("Extracted Text")

    st.write(pdf_text)


question = st.text_input("Ask something:")


if question:
    answer = answer_question(question)
    st.write(answer)