import faiss
import numpy as np

from embedding import model


def semantic_search(
    query: str,
    chunks: list[str],
    chunk_embeddings: np.ndarray,
    top_k: int = 3,
) -> list[dict[str, str | float]]:
    if top_k <= 0 or not chunks:
        return []

    embeddings = np.asarray(chunk_embeddings)
    if embeddings.ndim != 2 or embeddings.shape[0] != len(chunks):
        raise ValueError("chunk_embeddings must contain one vector per chunk")
    if embeddings.shape[1] == 0:
        raise ValueError("chunk_embeddings must have at least one dimension")

    vectors = np.array(embeddings, dtype=np.float32, order="C", copy=True)
    query_embedding = np.ascontiguousarray(
        model.encode([query], normalize_embeddings=True),
        dtype=np.float32,
    )
    if query_embedding.ndim != 2 or query_embedding.shape[1] != vectors.shape[1]:
        raise ValueError("query and chunk embeddings must have matching dimensions")

    faiss.normalize_L2(vectors)
    faiss.normalize_L2(query_embedding)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)

    scores, indices = index.search(query_embedding, min(top_k, len(chunks)))
    return [
        {"chunk": chunks[idx], "score": float(score)}
        for idx, score in zip(indices[0], scores[0])
    ]