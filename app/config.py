import os
from dotenv import load_dotenv

load_dotenv()

class settings:
    GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
    MILVUS_URL=os.getenv("MILVUS_CLUSTER_ENDPOINT")
    MILVUS_API_KEY=os.getenv("MILVUS_API_KEY")
    MILVUS_COLLECTION="rag_documents"

    GROQ_API_KEY=os.getenv("GROQ_API_KEY")
    GROQ_MODEL="llama-3.3-70b-versatile"
    GROQ_FALLBACK_API_KEY=os.getenv("GROQ_FALLBACK_API_KEY")

settings = settings()