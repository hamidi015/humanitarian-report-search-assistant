# f26-redi-ml-final-project-hamidi015

Welcome to your ReDI Machine Learning **Final Project** repository! Use this workspace to organize your dataset exploration, modeling code, notebooks, and final presentation.

---

## 📁 Project Structure

```text
f26-redi-ml-final-project-hamidi015/
├── .gitignore
├── pyproject.toml       # Python dependencies managed via uv
├── README.md            # Project overview and documentation
├── data/                # Datasets or instructions for downloading data
├── notebooks/           # Exploratory data analysis (EDA) & experiment notebooks (.ipynb)
├── scripts/             # Runnable entry-point scripts (training, evaluation, agents, etc.)
├── src/                 # Reusable Python modules (preprocessing, models, tools)
└── presentation/        # Final slides, visuals, or demo materials
```

---

## 🎯 Project Overview
Project Title
📘 Humanitarian Report Search Assistant using Semantic Search

Problem Statement
Humanitarian reports often contain hundreds of pages of information. Finding specific information manually is time-consuming and difficult.

This project helps users search and retrieve relevant information from large humanitarian reports using semantic search.

Dataset
The project uses:

UNDP Global Multidimensional Poverty Report 2026
IOM World Migration Report 2026
Total processed:

363 pages
Approximately 1 million characters

363 pages
Approximately 1 million characters
Approach
The system follows a Retrieval-Augmented Generation (RAG) workflow:

PDF Reports
     ↓
Text Extraction
     ↓
Chunking
     ↓
Embeddings
     ↓
FAISS Search
     ↓
Streamlit Interface

Technologies used:

Python
PyPDF
Sentence Transformers
FAISS
Streamlit
Results

✅ 2 humanitarian reports processed

✅ 363 pages analyzed

✅ 981 searchable chunks created

✅ Semantic search implemented

✅ Source tracking implemented

✅ Interactive Streamlit application built

✅ Migration report indexing fixed

✅ Keyword frequency analytics implemented

✅ Document-level statistics implemented

Example Questions
Semantic Search
What is multidimensional poverty?
How many people live in multidimensional poverty?
What causes migration?
What are migration pathways?
How does poverty affect children?
Keyword Analytics
How many times does migration appear?
How many times does poverty appear?
How many times does UNDP appear?
How many times does people appear?

Application Screenshots

Home Page
![alt text](presentation/screenshots/home_page.png)
Poverty Search Example
![alt text](presentation/screenshots/poverty_search.png)
Migration Search Example
![alt text](presentation/screenshots/migration_search.png)

## Future Improvements
RAG + LLM answer generation
Automatic report summaries
Additional humanitarian reports
Interactive dashboards
Advanced statistics and visualizations
Cloud deployment


## 🚀 Environment Setup

This project uses [`uv`](https://docs.astral.sh/uv/) for fast, reproducible Python environment management. `pyproject.toml` starts intentionally minimal (`dependencies = []`) so you can install only the libraries your project needs (whether classic ML, deep learning, or agentic/LLM tooling).

### 1. Install `uv`
If you haven't installed `uv` yet:
- **macOS / Linux:**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

### 2. Initialize Virtual Environment
Run `uv sync` from the repository root:
```bash
uv sync
```

### 3. Running Code & Adding Packages
- **Run a Python script:**
  ```bash
  uv run python src/main.py
  ```
- **Jupyter Notebooks (`.ipynb`) in VS Code:**
  Open your `.ipynb` file in VS Code, click **Select Kernel** -> **Python Environments...**, and choose this project's `.venv`.
- **Add an extra package:**
  ```bash
  uv add <package-name>
  ```

---

## 💡 Git Tips
- Always run `git pull origin main` before starting a new session.
- Keep large raw datasets or trained model binaries out of git if they exceed GitHub's file size limits (add them to `.gitignore` and document download instructions in `data/`).
- Commit and push your progress regularly!
