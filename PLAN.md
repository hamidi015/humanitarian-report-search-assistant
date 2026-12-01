Project Plan: Humanitarian Report Search Assistant using RAG
Team: Farid Ahmad Hamidi

Dataset / source:

UNDP Global Multidimensional Poverty Index 2026
IOM World Migration Report 2026
Project type: LLM / RAG (Retrieval-Augmented Generation)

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
Total chunks created: 1,969
Target:

Retrieve the most relevant document chunks that answer a user's question.
Known issues:

Large document sizes
PDF formatting inconsistencies
Extracted text may contain headers and page breaks
No labeled training data available
3. Success criteria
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
Out of scope
Fine-tuning large language models
Training custom language models
Multi-language translation
Voice assistants
Web deployment
5. Timeline & milestones
Date	What is committed in the repo	How we can check it	Owner
Dec 1	Environment setup, datasets downloaded, PDF extraction working	Scripts run successfully and PDFs load	Farid
Dec 3	Text chunking completed	Chunk counts logged in console	Farid
Dec 5	Embeddings generated and stored	Embedding generation script runs	Farid
Dec 7	FAISS semantic search implemented	User queries return relevant chunks	Farid
Dec 8	Streamlit interface completed	Local demo works	Farid
Dec 9	Final presentation	Slides in repository and demo presented	Farid
6. Risks & fallback
Risk	Fallback
Embedding libraries incompatible with Python version	Use Python 3.12 environment
PDF extraction quality issues	Clean extracted text manually or use alternative PDF loaders
Time limitations	Deliver working retrieval system without advanced UI
Large document processing time	Use smaller document subsets during development
7. Plan changes
Initial project scope focuses on two humanitarian reports from UNDP and IOM.

Additional reports from WFP, UNHCR, or the World Bank may be added later if time permits.

The project may be expanded with answer generation and additional evaluation metrics depending on development progress.