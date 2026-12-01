import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

print("Loading search engine...")

# Load FAISS index
index = faiss.read_index("data/vector_store/reports.index")

# Load chunks
with open("data/vector_store/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Search engine ready!")
print("Type 'exit' to quit.\n")

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    question_embedding = model.encode([question])

    distances, indices = index.search(
        np.array(question_embedding),
        k=3
    )

    print("\nTop Results:\n")

    for idx in indices[0]:
        print("=" * 80)
        print(chunks[idx][:1000])
        print()

    print("-" * 80)