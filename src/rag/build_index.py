from pathlib import Path
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

CHUNK_SIZE = 1000

pdf_folder = Path("data/reports")

all_chunks = []

for pdf_file in pdf_folder.glob("*.pdf"):
    print(f"Processing: {pdf_file.name}")

    reader = PdfReader(pdf_file)

    full_text = ""

    for page in reader.pages[3:]:
        text = page.extract_text()

        if text:
            full_text += text

    chunks = [
        full_text[i:i + CHUNK_SIZE]
        for i in range(0, len(full_text), CHUNK_SIZE)
    ]

    for chunk in chunks:
        all_chunks.append({
            "source": pdf_file.name,
            "text": chunk
        })

print(f"\nTotal chunks: {len(all_chunks)}")

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(
    [item["text"] for item in all_chunks]
)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings))

faiss.write_index(index, "data/vector_store/reports.index")

with open("data/vector_store/chunks.pkl", "wb") as f:
    pickle.dump(all_chunks, f)

print("\nIndex saved successfully!")