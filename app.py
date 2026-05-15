import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import streamlit as st
import tempfile

from loaders.pdf_loader import load_pdf
from processing.embeddings import get_embeddings
from processing.chunker import split_documents
from vectorstore.faiss_db import create_vector_store
from rag.rag_chain import build_rag_chain

st.title("📄 PDF Chatbot (Modular RAG) 🤖")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:

    # Save file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    st.success("✅ PDF Uploaded")

    # Step 1: Load
    documents = load_pdf(file_path)

    # Step 2: Split
    docs = split_documents(documents)

    # Step 3: Embeddings
    embeddings = get_embeddings()

    # Step 4: FAISS
    retriever = create_vector_store(docs, embeddings)

    # Step 5: RAG Chain
    qa_chain = build_rag_chain(retriever)

    # User input
    query = st.text_input("Ask your question:")

    if st.button("Send"):

        if query:
            with st.spinner("Generating..."):
                answer = qa_chain.invoke(query)

            st.write("### ✅ Answer:")
            st.write(answer)

        else:
            st.warning("Enter a question")

else:
    st.info("Upload a PDF to start")