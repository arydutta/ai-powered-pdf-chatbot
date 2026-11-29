import faiss
import numpy as np
import ollama

from pdf_reader import extract_text_from_pdf
from chunking import create_chunks
from sentence_transformers import SentenceTransformer

# ==========================================
# Load PDF
# ==========================================

print("Loading PDF...")

text = extract_text_from_pdf("2312.10997v5.pdf")

if not text.strip():
    print("No text found in PDF.")
    exit()

# ==========================================
# Create Chunks
# ==========================================

chunks = create_chunks(text, 1000)

print(f"Created {len(chunks)} chunks")

# ==========================================
# Load Embedding Model
# ==========================================

print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# ==========================================
# Create Embeddings
# ==========================================

print("Creating embeddings...")

embeddings = embedding_model.encode(
    chunks,
    normalize_embeddings=True
)

embeddings = np.array(
    embeddings,
    dtype="float32"
)

# ==========================================
# Create FAISS Index
# ==========================================

index = faiss.IndexFlatIP(
    embeddings.shape[1]
)

index.add(embeddings)

print("FAISS index ready.")
print("Chatbot ready!")

# ==========================================
# Chat Loop
# ==========================================

while True:

    query = input(
        "\nAsk a question (type exit to quit): "
    )

    if query.lower() == "exit":
        break

    # ======================================
    # Query Embedding
    # ======================================

    query_embedding = np.array(
        [
            embedding_model.encode(
                query,
                normalize_embeddings=True
            )
        ],
        dtype="float32"
    )

    # ======================================
    # Retrieve Context
    # ======================================

    distances, indices = index.search(
        query_embedding,
        5
    )

    print("\nSimilarity Scores:")
    print(distances[0])

    context = "\n\n".join(
        [chunks[i] for i in indices[0]]
    )

    print("\nRetrieved Context:")
    print("=" * 60)
    print(context[:2000])
    print("=" * 60)

    # ======================================
    # Prompt
    # ======================================

    prompt = f"""
You are answering questions about a research paper.

Use ONLY the provided context.

If the answer cannot be found in the context,
reply exactly:

"I could not find that information in the document."

Context:
{context}

Question:
{query}

Answer:
"""

    # ======================================
    # LLM Call
    # ======================================

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nAnswer:")
    print(response["message"]["content"])