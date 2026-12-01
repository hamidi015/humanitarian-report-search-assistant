from pypdf import PdfReader
from pathlib import Path

pdf_folder = Path("data/reports")

for pdf_file in pdf_folder.glob("*.pdf"):
    print("\n" + "=" * 50)
    print(f"Reading: {pdf_file.name}")

    reader = PdfReader(pdf_file)

    print(f"Pages: {len(reader.pages)}")

    full_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            full_text += text

    print(f"Characters extracted: {len(full_text)}")