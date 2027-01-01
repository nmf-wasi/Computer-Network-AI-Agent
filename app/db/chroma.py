import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

CUTOFF = 1.1
DB_DIR = Path(__file__).parent / "chroma_db"

resources = {}
# plain dictionary that holds the model and the client once they’re loaded.


def load_resources():
    resources["model"] = SentenceTransformer("all-MiniLM-L6-v2")
    resources["db"] = chromadb.PersistentClient(path=str(DB_DIR))


def search_notes(question):
    """search user's computer networks course notes"""

    collection = resources["db"].get_collection("CN_notes")
    question_vector = resources["model"].encode(question).tolist()
    results = collection.query(query_embeddings=[question_vector], n_results=3)
    pages = []
    for meta, distance in zip(results["metadatas"][0], results["distances"][0]):
        if distance <= CUTOFF and meta["page"] not in pages:
            pages.append(meta["page"])
    return [
        {"pages": p, "text": "\n".join(collection.get(where={"page": p})["documents"])}
        for p in pages
    ]
