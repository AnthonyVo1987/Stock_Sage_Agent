# OpenAI Standalone Application Migration Guide

This guide provides a step-by-step process for migrating the standalone OpenAI CLI and React GUI application to a new, independent repository.

## 1. Create a New GitHub Repository

- Create a new, empty repository on GitHub.
- Do not initialize it with a `README`, `.gitignore`, or `LICENSE` file.

## 2. Clone the New Repository

- Clone the newly created repository to your local machine.

## 3. Copy Application Files

- Copy the following files and directories from the original repository to the new repository:
  - `src/`
  - `frontend_OpenAI/`
  - `.env.example`
  - `pyproject.toml`
  - `pytest.ini`
  - `README.md` (the one specific to the standalone app)

## 4. Set Up the Python Environment

- Create a virtual environment:
  ```bash
  python -m venv .venv
  source .venv/bin/activate
  ```
- Install the required Python dependencies:
  ```bash
  pip install -r requirements.txt
  ```
  *Note: You may need to generate a `requirements.txt` file if one does not exist.*

## 5. Set Up the Frontend Environment

- Navigate to the `frontend_OpenAI` directory:
  ```bash
  cd frontend_OpenAI
  ```
- Install the Node.js dependencies:
  ```bash
  npm install
  ```

## 6. Configure API Keys

- Create a `.env` file from the `.env.example`:
  ```bash
  cp .env.example .env
  ```
- Add your Polygon.io and OpenAI API keys to the `.env` file.

## 7. Run the Application

- **Start the FastAPI Server:**
  ```bash
  uvicorn src.main:app --reload
  ```
- **Start the React Frontend:**
  ```bash
  npm run dev --prefix frontend_OpenAI
  ```
- **Run the CLI:**
  ```bash
  python src.main.py
  ```

## 8. Commit and Push to the New Repository

- Add all the files to the Git staging area:
  ```bash
  git add .
  ```
- Commit the files:
  ```bash
  git commit -m "Initial commit: Migrate OpenAI CLI and React GUI application"
  ```
- Push the changes to the new repository:
  ```bash
  git push origin main
  ```
