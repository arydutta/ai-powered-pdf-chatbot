import ollama
import streamlit as st

from pdf_reader import extract_text_from_pdf
from chunking import create_chunks
from embedding import create_embeddings
from semanticSearch import semantic_search


st.set_page_config(
    page_title="AI PDF Chatbot",
    layout="wide"
)

st.title("📄 AI PDF Chatbot")


@st.cache_resource
def process_pdf(pdf_path):
    """
    Extract text, create chunks,
    and generate embeddings only once.
    """

    content = extract_text_from_pdf(pdf_path)
    # st.write("PDF Length:", len(content))
    # st.write(content[:1000])

    chunks = create_chunks(
        content,
        1000
    )
    # st.write("Number of chunks:", len(chunks))

    # if len(chunks) > 0:
    #     st.write(chunks[0])

    embeddings = create_embeddings(
        chunks
    )

    return chunks, embeddings


# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display old messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Upload PDF
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.success("PDF uploaded successfully!")

    with st.spinner("Processing PDF..."):

        chunks, chunk_embeddings = process_pdf(
            "temp.pdf"
        )

    st.success(
        f"PDF processed successfully! "
        f"Created {len(chunks)} chunks."
    )

    question = st.chat_input(
        "Ask a question about the PDF"
    )

    if question:

        # show user message
        st.chat_message("user").write(question)

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        # Retrieve relevant chunks
        results = semantic_search(
            question,
            chunks,
            chunk_embeddings,
            top_k=5
        )

        # st.write("Search Results:")
        # st.write(results)

        context = "\n\n".join(
            [
                result["chunk"]
                for result in results
            ]
        )

        prompt = f"""
You are answering questions about a document.

Use ONLY the provided context.

If the answer cannot be found in the context,
reply exactly:

"I could not find that information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

        with st.spinner("Generating answer..."):
            # st.subheader("Retrieved Context")
            # st.write(context[:3000])
            response = ollama.chat(
                model="llama3",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            answer = response["message"]["content"]

        st.chat_message("assistant").write(
            answer
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )