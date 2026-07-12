from langchain_community.document_loaders import PyPDFLoader
import tempfile
import os

def load_pdf(uploaded_file):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    loader = PyPDFLoader(temp_path)
    documents = loader.load()

    # Replace temporary path with original uploaded filename
    for doc in documents:
        doc.metadata["source"] = uploaded_file.name

    os.remove(temp_path)

    return documents
