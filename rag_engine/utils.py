import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def load_pdfs(data_path: str):
    """Load all PDF files from the given directory into Document objects."""
    documents = []
    for filename in os.listdir(data_path):
        if filename.lower().endswith(".pdf"):
            file_path = os.path.join(data_path, filename)
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())
    return documents


def split_documents(documents, chunk_size: int = 1000, chunk_overlap: int = 200):
    """Split documents into overlapping chunks for accurate semantic retrieval."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(documents)


def get_embeddings():
    """Load the local HuggingFace embedding model."""
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def create_vector_store(chunks, vector_store_path: str):
    """Generate embeddings for chunks and save the FAISS index to disk."""
    embeddings = get_embeddings()
    vector_store = FAISS.from_documents(chunks, embeddings)
    vector_store.save_local(vector_store_path)
    return vector_store


def load_vector_store(vector_store_path: str):
    """Load an existing FAISS index from disk."""
    embeddings = get_embeddings()
    return FAISS.load_local(
        vector_store_path,
        embeddings,
        allow_dangerous_deserialization=True,
    )
