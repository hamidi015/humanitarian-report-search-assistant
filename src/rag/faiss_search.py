from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

chunks = [
    "Migration is a defining feature of the modern world.",
    "More than one billion people live in multidimensional poverty.",
    "International migration affects all regions."
]

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings))

question = "What is poverty?"

question_embedding = model.encode([question])

distances, indices = index.search(
    np.array(question_embedding),
    k=2
)

print("Top results:\n")

for idx in indices[0]:
    print(chunks[idx])