from pypdf import PdfReader
from pathlib import Path

CHUNK_SIZE = 500

pdf_folder = Path("data/reports")

all_chunks = []

for pdf_file in pdf_folder.glob("*.pdf"):
    reader = PdfReader(pdf_file)

    full_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            full_text += text

    chunks = [
        full_text[i:i + CHUNK_SIZE]
        for i in range(0, len(full_text), CHUNK_SIZE)
    ]

    print(f"{pdf_file.name}")
    print(f"Chunks created: {len(chunks)}")

    all_chunks.extend(chunks)

print("\nTotal chunks:", len(all_chunks))