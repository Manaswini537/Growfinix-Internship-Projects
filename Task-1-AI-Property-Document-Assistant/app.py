from utils.pdf_loader import load_pdf
from utils.text_splitter import split_documents
from utils.embeddings import get_embeddings
from utils.vector_store import create_vector_store
from utils.retriever import retrieve_documents
from utils.llm import get_llm
from utils.rag_chain import generate_answer
import streamlit as st

st.set_page_config(
    page_title="AI Property Document Assistant",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 AI Property Document Assistant")

st.markdown("""
Ask questions about property brochures, contracts and documents using AI.
""")

st.divider()

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload Property PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.success(f"Uploaded {len(uploaded_files)} file(s).")

        all_docs = []

        for pdf in uploaded_files:
            docs = load_pdf(pdf)
            chunks = split_documents(docs)
            all_docs.extend(chunks)
        vector_db = create_vector_store(all_docs)
        st.write(f"📄 Total document chunks: {len(all_docs)}")
        st.success("✅ Documents stored successfully in ChromaDB!")
        

with col2:
    st.subheader("💬 Chat with Documents")

    question = st.text_input(
        "Ask a question about your uploaded property documents"
    )

    if st.button("Ask AI"):
        if not uploaded_files:
            st.warning("Please upload at least one PDF.")
        elif question == "":
            st.warning("Please enter a question.")
        else:

            with st.spinner("Searching documents..."):

                results = retrieve_documents(vector_db, question)

                with st.spinner("AI is thinking..."):

                    answer = generate_answer(question, results)

                st.success("Answer Generated!")

                st.write(answer)

                st.divider()

                st.subheader("Sources")

                for doc in results:
                    st.caption(
                        f"{doc.metadata.get('source','Unknown')} | Page {doc.metadata.get('page','?')}"
                    )
