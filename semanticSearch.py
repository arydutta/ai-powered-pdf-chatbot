import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from embedding import model


def semantic_search(
    query: str,
    chunks: list[str],
    chunk_embeddings,
    top_k: int = 3
):
    # Convert user question to embedding
    query_embedding = model.encode([query])

    # Compare question with all chunk embeddings
    similarities = cosine_similarity(
        query_embedding,
        chunk_embeddings
    )[0]

    # Get indices of highest scores
    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for idx in top_indices:
        results.append({
            "chunk": chunks[idx],
            "score": similarities[idx]
        })

    return results