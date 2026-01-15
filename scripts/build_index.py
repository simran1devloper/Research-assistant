import os
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings


DATA_DIR = "rag_data"
INDEX_DIR = "vector_store/faiss_index"

os.makedirs(INDEX_DIR, exist_ok=True)

# Load internal documents
loader = DirectoryLoader(
    DATA_DIR,
    glob="**/*",
    show_progress=True
)
docs = loader.load()

# Gemini embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001"
)

# Build FAISS index
db = FAISS.from_documents(docs, embeddings)
db.save_local(INDEX_DIR)

print("✅ FAISS index built using Gemini embeddings")
