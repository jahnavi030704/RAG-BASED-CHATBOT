
import chromadb
import numpy as np

from pathlib import Path
from ingest import load_dataset, prepare_documents

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset and documents
df = load_dataset()
documents = prepare_documents(df)

# Load saved embeddings
embeddings_path = BASE_DIR / "data" / "embeddings.npy"
embeddings = np.load(embeddings_path)

# Create persistent ChromaDB database
client = chromadb.PersistentClient(
    path=str(BASE_DIR / "data" / "chroma_db")
)

# Create collection
collection = client.get_or_create_collection(
    name="college_faq"
)

# Add documents and embeddings
collection.upsert(
    ids=[str(i) for i in range(len(documents))],
    documents=documents,
    embeddings=embeddings.tolist(),
    metadatas=[
        {"question": str(row["question"])}
        for _, row in df.iterrows()
    ]
)

print("Vector Database Created Successfully!")

print("Total Documents Stored:", collection.count())
