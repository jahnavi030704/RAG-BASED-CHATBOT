
from sentence_transformers import SentenceTransformer
from ingest import load_dataset, prepare_documents
from pathlib import Path
import numpy as np

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
df = load_dataset()

# Prepare text documents
documents = prepare_documents(df)

# Load embedding model
print("Loading Embedding Model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert documents into embeddings
embeddings = model.encode(
    documents,
    convert_to_numpy=True
)

# Save embeddings
output_path = BASE_DIR / "data" / "embeddings.npy"

np.save(output_path, embeddings)

print("\nEmbeddings Created Successfully!")

print("Total Documents:", len(documents))
print("Embedding Shape:", embeddings.shape)
print("Embeddings Saved At:", output_path)
