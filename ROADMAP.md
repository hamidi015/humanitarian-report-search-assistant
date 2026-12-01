Project Roadmap
Humanitarian Report Search Assistant
Project Goal
Build a simple AI-powered search system that allows users to ask questions and find information inside humanitarian reports.

The system will search documents from:

UNDP
IOM
and return the most relevant sections.

Phase 1: Project Setup ✅
Completed

Clone GitHub repository
Create virtual environment
Install required libraries
Set up project structure
Create plan document
Deliverables:

Repository running
Environment working
Dependencies installed
Status: ✅ COMPLETE

Phase 2: Data Collection ✅
Completed

Documents collected:

UNDP Poverty Report 2026
IOM World Migration Report 2026
Total data:

363 pages
Nearly 1 million characters
Status: ✅ COMPLETE

Phase 3: Text Processing ✅
Completed

Tasks:

Read PDF files
Extract text
Count pages
Create chunks
Results:

1,969 text chunks created
Status: ✅ COMPLETE

Phase 4: Embeddings ✅
Completed

Tasks:

Install Sentence Transformers
Generate embeddings
Test vector generation
Model:

all-MiniLM-L6-v2
Status: ✅ COMPLETE

Phase 5: Semantic Search
Current Phase

Tasks:

Create FAISS vector index
Store embeddings
Search similar chunks
Return top results
Expected Result:

User asks:

"What causes migration?"

System returns:

Most relevant sections from IOM report.

Status: 🔄 IN PROGRESS

Phase 6: User Interface
Tasks:

Create simple Streamlit application
Ask question
Display results
Show document source
Status: ⬜ NOT STARTED

Phase 7: Testing
Tasks:

Test migration questions
Test poverty questions
Measure search relevance
Improve retrieval quality
Status: ⬜ NOT STARTED

Phase 8: Presentation
Tasks:

Create slides
Record screenshots
Demonstrate searches
Explain workflow
Status: ⬜ NOT STARTED

Final Workflow
PDF Reports ↓ Text Extraction ↓ Chunking ↓ Embeddings ↓ FAISS Search ↓ Question ↓ Relevant Results ↓ Display Answer

Definition of Success
The project is successful if:

User can ask a question.
System finds relevant text.
Results come from report content.
System runs locally.
Project can be demonstrated during final presentation.