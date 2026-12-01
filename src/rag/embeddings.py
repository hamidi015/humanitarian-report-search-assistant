from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sample_chunks = [
    "Migration is a defining feature of the modern world.",
    "More than one billion people live in multidimensional poverty."
]

embeddings = model.encode(sample_chunks)

print("Embedding shape:", embeddings.shape)