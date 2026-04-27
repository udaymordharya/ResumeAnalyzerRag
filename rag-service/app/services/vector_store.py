from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings()
    return FAISS.from_documents(chunks, embeddings)