import chromadb
from sentence_transformers import SentenceTransformer

embedder = SentenceTransformer("all-MiniLM-L6-v2")
chroma = chromadb.PersistentClient(path="./chromadb")
collection = chroma.get_or_create_collection("contracts")

def retrieve_context(query: str, contract_id: str, top_k: int = 20) -> str:
    query_embedding = embedder.encode([query]).tolist()

    # Fetch more results so we can filter by contract_id prefix
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, max(1, collection.count()))
    )

    if not results["documents"][0]:
        return "No relevant context found."

    # Filter docs whose IDs start with this contract_id
    filtered_docs = []
    for doc, doc_id in zip(results["documents"][0], results["ids"][0]):
        if doc_id.startswith(contract_id):
            filtered_docs.append(doc)

    if not filtered_docs:
        # Fallback: return top results without filtering
        filtered_docs = results["documents"][0][:4]

    return "\n\n".join(filtered_docs[:4])