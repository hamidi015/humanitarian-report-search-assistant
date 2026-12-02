Humanitarian Report Search Assistant using RAG
Problem
Humanitarian reports are large and difficult to search manually.

Users may need to search hundreds of pages to find information.

Solution
A RAG-based search assistant that finds relevant information from reports.

Dataset
UNDP Global Multidimensional Poverty Report 2026
IOM World Migration Report 2026
Technologies
Python
PyPDF
Sentence Transformers
FAISS
Streamlit
Workflow
PDF Reports ↓ Text Extraction ↓ Chunking ↓ Embeddings ↓ FAISS Search ↓ Results

Results
363 pages processed
~1 million characters extracted
985 searchable chunks
Real-time semantic search
Future Improvements
More humanitarian reports
Better result ranking
Source attribution
Generated summaries