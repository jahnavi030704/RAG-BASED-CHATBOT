
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load embedding model
print("Loading Embedding Model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(
    path=str(BASE_DIR / "data" / "chroma_db")
)

collection = client.get_collection(
    name="college_faq"
)


def retrieve_context(question, top_k=3):

    # Convert user question into embedding
    question_embedding = model.encode(
        question
    ).tolist()

    # Search relevant documents
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count())
    )

    return results


# Main program
if __name__ == "__main__":

    user_question = input("\nAsk your College Question: ")

    results = retrieve_context(user_question)

    print("\nRetrieved Context:")

    for i, document in enumerate(results["documents"][0]):

        print(f"\nResult {i+1}:")
        print(document)

        print(
            "Distance:",
            results["distances"][0][i]
        )
