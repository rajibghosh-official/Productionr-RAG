import time
import logfire
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.config import settings

BATCH_SIZE=50
_GIMINI_DIM=3072
_FALLBACK_DIM=768

_active_model=None
_model_type:str|None=None

def _probe_gemini():
    #try one embed call to verify Gemini is reachable. Returns model or none.
    try:
        model=GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-2-prevew",
            google_api_key=settings.GEMINI_API_KEY,
        )
        model.embed_query("probe")
        logfire.info("Gemini embeddings ready (gemini-embedding-2-preview,,3072-dim).")
        return model
    except Exception as e:
        logfire.warning(f"Gemini probe failed {e}. Will use sentence-transformers fallback.")
        return None


def _load_fallback():
    return

def _init():
    return

def get_embedding_dim()->int:
    #Return the vector dimention for the active model. Call after _init().
    return

def _embed_batch(batch: list[str])->list[list[float]]:
    return

def embed_query(query: str)->list[float]:
    return

def embed_texts(texts: list[str])->list[list[float]]:
    _init