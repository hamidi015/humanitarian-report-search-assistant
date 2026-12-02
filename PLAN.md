Project Plan: Humanitarian Report Search Assistant using RAG
Team: Farid Ahmad Hamidi

Dataset / source:

UNDP Global Multidimensional Poverty Index 2026
IOM World Migration Report 2026
Project type: Semantic Search & Retrieval System using Embeddings and FAISS

1. Goal & why
Humanitarian organizations publish large reports containing valuable information about poverty, migration, development, and displacement. These documents can be hundreds of pages long, making it difficult for users to quickly find relevant information.

The goal of this project is to build an AI-powered Humanitarian Knowledge Assistant that allows users to ask questions in natural language and receive answers from official UN and NGO reports.

The system will help users save time by searching documents automatically and retrieving relevant information.

Example questions:

What are the main drivers of migration?
How many people live in multidimensional poverty?
What are the key findings of the World Migration Report 2026?
Summarize the poverty report.
2. Data
Source:

UNDP Global Multidimensional Poverty Index 2026
IOM World Migration Report 2026
Size:

UNDP Report: 25 pages
IOM Report: 338 pages
Total extracted text: approximately 984,000 characters
Total chunks created: 981
Target:

Retrieve the most relevant document chunks that answer a user's question.
Known issues:

Large document sizes
PDF formatting inconsistencies
Extracted text may contain headers and page breaks
No labeled training data available
3. Success criteria: Keyword frequency statistics
Ability to provide document-level word occurrence analytics
Metric:

Retrieval relevance
Ability to retrieve useful document chunks for user questions
Manual evaluation of answer quality
Baseline:

Traditional keyword search
"Good enough" means:

Users receive relevant answers with supporting information from the reports.
The system successfully retrieves useful document sections for most test questions.
4. Scope
In scope

PDF text extraction
Text chunking
Sentence embeddings
FAISS vector database
Semantic search
Question-answer interface
Streamlit application
Source citation of retrieved documents
Keyword frequency analysis
Document-level statistics
Report source tracking
Interactive Streamlit interface
Source citation of retrieved documents
Out of scope
Fine-tuning large language models
Training custom language models
Multi-language translation
Voice assistants
Web deployment
5. Timeline & milestones

Date    What is committed in the repo   How we can check it Owner

Dec 1   Environment setup, datasets downloaded, PDF extraction working   Scripts run successfully and PDFs load   Farid

Dec 3   Text chunking completed   Chunk counts logged in console   Farid

Dec 5   Embeddings generated and stored   Embedding generation script runs   Farid

Dec 7   FAISS semantic search implemented   User queries return relevant chunks   Farid

Dec 8   Streamlit interface completed   Local demo works   Farid

Dec 9   Source tracking and migration indexing fixed   Search results correctly identify report sources   Farid

Dec 10   Keyword analytics feature added   Users can count word occurrences across reports   Farid

Dec 11   UI improvements completed   Collapsible examples and improved search experience work correctly   Farid

Dec 12   Final presentation and project documentation completed   Slides, README and demo available   Farid

6. Risks & fallback
Risk	Fallback
Embedding libraries incompatible with Python version	Use Python 3.12 environment
PDF extraction quality issues	Clean extracted text manually or use alternative PDF loaders
Time limitations	Deliver working retrieval system without advanced UI
Large document processing time	Use smaller document subsets during development
7. Plan changes
Initial project scope focused on semantic search across two humanitarian reports from UNDP and IOM.

During development, the project was expanded to include:

- Source tracking for retrieved results
- Improved indexing of migration report content
- Keyword frequency analytics
- Document-level statistics
- Enhanced Streamlit user interface

Future versions may include:

- RAG + LLM answer generation
- Support for additional humanitarian reports
- Automatic summaries
- Advanced analytics and visualizations


The project may be expanded with answer generation and additional evaluation metrics depending on development progress.