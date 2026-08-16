from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings

load_dotenv()

CHROMA_DIR = "chroma_db"


def create_rag():
    # Local embedding model
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    # Load existing ChromaDB
    vectorstore = Chroma(
        collection_name="infosys_financial_reports",
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )

    # Local LLM
    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )

    return vectorstore, llm


def ask_question(question):
    vectorstore, llm = create_rag()

    # Retrieve relevant chunks
    results = vectorstore.similarity_search(
        question,
        k=15
    )

    # Remove duplicate chunks
    documents = []
    seen = set()

    for doc in results:
        key = (
            doc.metadata.get("source", ""),
            doc.page_content
        )

        if key not in seen:
            seen.add(key)
            documents.append(doc)

    # Build context
    context_parts = []

    for doc in documents:
        source = doc.metadata.get("source", "Unknown")

        context_parts.append(
            f"Source: {source}\n"
            f"{doc.page_content}"
        )

    context = "\n\n".join(context_parts)

    # Prompt for local LLM
    prompt = f"""
You are Infosys Financial Intelligence, a financial
report question-answering assistant.

Answer the user's question using ONLY the retrieved
Infosys financial report context below.

IMPORTANT RULES:

1. Use only information present in the retrieved context.
2. Do not invent or guess financial figures.
3. Carefully identify the requested financial year.
4. Do not confuse annual figures with quarterly figures.
5. If the question asks about a specific quarter,
   use information from that quarter's report when available.
6. If a table contains multiple years, select the value
   corresponding to the year requested by the user.
7. Give a concise and clear answer.
8. Include the source filename in your answer.
9. If the answer cannot be found in the context, say:
   "I could not find this information in the provided reports."

Retrieved Financial Report Context:

{context}

User Question:

{question}

Now provide the final answer.
"""

    response = llm.invoke(prompt)

    return response.content, documents


if __name__ == "__main__":

    print("=" * 60)
    print("Infosys Financial Intelligence")
    print("Local RAG System - Ollama")
    print("=" * 60)

    question = input(
        "\nAsk a question about Infosys financial reports: "
    )

    if not question.strip():
        print("\nPlease enter a question.")
        exit()

    print("\nSearching financial reports...\n")

    answer, documents = ask_question(question)

    print("ANSWER:")
    print("-" * 60)
    print(answer)

    print("\nSOURCES:")
    print("-" * 60)

    sources = []

    for document in documents:
        source = document.metadata.get(
            "source",
            "Unknown"
        )

        if source not in sources:
            sources.append(source)

    for source in sources:
        print("-", source)

    print("\n" + "=" * 60)