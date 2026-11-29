import faiss
import numpy as np

vectors = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [1, 1, 1, 1]
], dtype="float32")

dimension = vectors.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(vectors)
print("Vectors stored:", index.ntotal)
