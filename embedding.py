import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def create_embeddings(chunks: list[str]) -> np.ndarray:
    return model.encode(
        chunks,
        normalize_embeddings=True
    )
