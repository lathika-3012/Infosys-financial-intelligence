from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader


load_dotenv()

DATA_DIR = Path("data")
CHROMA_DIR = "chroma_db"


def load_documents():
    documents = []

    for pdf_file in DATA_DIR.glob("*.pdf"):
        reader = PdfReader(pdf_file)

        text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            text += page_text + "\n"

        documents.append({
            "filename": pdf_file.name,
            "text": text
        })

    return documents


def create_chunks(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for document in documents:
        document_chunks = splitter.split_text(document["text"])

        for chunk_number, chunk in enumerate(document_chunks, start=1):
            chunks.append({
                "text": chunk,
                "filename": document["filename"],
                "chunk_number": chunk_number
            })

    return chunks


def build_vector_database(chunks):
    embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)
    

    texts = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "source": chunk["filename"],
            "chunk": chunk["chunk_number"]
        }
        for chunk in chunks
    ]

    vectorstore = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
        persist_directory=CHROMA_DIR,
        collection_name="infosys_financial_reports"
    )

    return vectorstore


if __name__ == "__main__":
    print("Loading PDF files...")

    documents = load_documents()

    print(f"Loaded {len(documents)} PDF files.")

    print("Creating improved text chunks...")

    chunks = create_chunks(documents)

    print(f"Created {len(chunks)} chunks.")

    print("Creating ChromaDB vector database...")

    build_vector_database(chunks)

    print("ChromaDB created successfully!")