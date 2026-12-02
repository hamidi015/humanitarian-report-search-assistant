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

print("=" * 60)
print("Example Questions")
print("=" * 60)

print("1. What is multidimensional poverty?")
print("2. How many people live in multidimensional poverty?")
print("3. What causes migration?")
print("4. What are migration pathways?")
print("5. How does poverty affect children?")
print("6. What is international migration?")

print("\nType your own question below.")
print("=" * 60)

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

        chunk = chunks[idx]

        print("=" * 80)

        print(f"Source: {chunk['source']}")

        print()

        print(chunk["text"][:1000])

        print()

    print("-" * 80)