from langchain_community.vectorstores import Chroma
from utils.embeddings import get_embeddings


def create_vector_store(documents):

    embeddings = get_embeddings()

    vector_db = Chroma.from_documents(
        documents,
        embedding=embeddings,
        persist_directory="database"
    )

    return vector_db
