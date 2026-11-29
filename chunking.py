def create_chunks(text: str, chunk_size: int) -> list[str]:

    chunks = [
        "Machine learning is a subset of artificial intelligence.",
        "Python is widely used in data science.",
        "Deep learning uses neural networks."
    ]

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks