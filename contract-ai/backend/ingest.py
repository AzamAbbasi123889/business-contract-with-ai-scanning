import fitz  # PyMuPDF
import chromadb
from sentence_transformers import SentenceTransformer
import os

embedder = SentenceTransformer("all-MiniLM-L6-v2")
chroma = chromadb.PersistentClient(path="./chromadb")
collection = chroma.get_or_create_collection("contracts")

def ingest_contract(pdf_path: str, contract_id: str):
    # Extract text from PDF
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()

    if not full_text.strip():
        return {"error": "Could not extract text from PDF"}

    # Split into chunks
    words = full_text.split()
    chunks = []
    for i in range(0, len(words), 400):
        chunk = " ".join(words[i:i+500])
        chunks.append(chunk)

    # Generate embeddings
    embeddings = embedder.encode(chunks).tolist()

    # Store in ChromaDB
    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=[f"{contract_id}_chunk_{i}" for i in range(len(chunks))]
    )

    return {
        "message": f"Contract ingested successfully",
        "chunks": len(chunks),
        "contract_id": contract_id
    }