import ollama

from pdf_reader import extract_text_from_pdf
from chunking import create_chunks
from embedding import create_embeddings
from semanticSearch import semantic_search


PDF_FILE = "2312.10997v5.pdf"


def main():

    print("Loading PDF...")

    content = extract_text_from_pdf(
        PDF_FILE
    )

    chunks = create_chunks(
        content,
        1000
    )

    print(
        f"Created {len(chunks)} chunks"
    )

    print(
        "Creating embeddings..."
    )

    chunk_embeddings = create_embeddings(
        chunks
    )

    print(
        "Chatbot ready!"
    )

    while True:

        question = input(
            "\nAsk a question "
            "(type exit to quit): "
        )

        if question.lower() == "exit":
            break

        results = semantic_search(
            question,
            chunks,
            chunk_embeddings,
            top_k=5
        )

        context = "\n\n".join(
            [
                result["chunk"]
                for result in results
            ]
        )

        print("\nRetrieved Context:")
        print("=" * 60)
        print(context[:2000])
        print("=" * 60)

        prompt = f"""
You are answering questions about a research paper.

Use ONLY the provided context.

If the answer cannot be found in the context,
say:

"I could not find that information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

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
        print(
            response["message"]["content"]
        )


if __name__ == "__main__":
    main()