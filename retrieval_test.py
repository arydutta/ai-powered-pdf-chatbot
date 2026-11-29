import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

chunks = [
    "Machine learning is a subset of artificial intelligence.",
    "Python is popular for data science.",
    "Deep learning uses neural networks."
]

embeddings = model.encode(chunks)

embeddings = np.array(
    embeddings,
    dtype="float32"
)
#creates a vector database
#IndexFlatL2 FAISS calculates Euclidean Distance
# Distance between Query and Chunk 0
# Distance between Query and Chunk 1
# Distance between Query and Chunk 2
index = faiss.IndexFlatL2(
    embeddings.shape[1]
)
#stores al chunk vectors in FAISS
index.add(embeddings)

query = "What is machine learning?"
#FAISS can understand the question. below convenrt qiestion to vector
query_embedding = np.array(
    [model.encode(query)],
    dtype="float32"
)
#Compare my question vector with every vector in FAISS and return the 1 closest result.
distances, indices = index.search(
    query_embedding,
    1 #This is k. It means Return top 1 result
)

print("Best Match:")
print(chunks[indices[0][0]])