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

> Replace this section with a short summary of your final project.

- **Problem Statement:** What question or task are you solving?
- **Dataset:** Where does the data come from and what features does it contain?
- **Approach & Models:** Which ML models or techniques did you evaluate?
- **Results:** Key metrics and takeaways from your experiments.

---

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
