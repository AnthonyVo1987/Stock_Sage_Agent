# GPT-5 Financial Analysis Tool

This project provides a powerful and intuitive suite of tools for financial analysis, leveraging the capabilities of the GPT-5 language model through the OpenAI Agents SDK and the Polygon.io Market Data Platform.

## Features

- **Natural Language Queries:** Ask complex financial questions in plain English.
- **Multi-Interface Access:** Interact with the tool through a command-line interface (CLI), a FastAPI server, or a React-based graphical user interface (GUI).
- **Comprehensive Data:** Access a wide range of financial data, including stock trades, aggregates, and ticker details.
- **Rich Output:** Receive detailed and well-formatted responses, including markdown reports and interactive charts.

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- `uv` package manager
- OpenAI API Key
- Polygon.io API Key

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/gpt5-financial-analysis.git
    cd gpt5-financial-analysis
    ```

2.  **Set up your API keys:**
    ```bash
    cp .env.example .env
    ```
    Edit the `.env` file to add your Polygon.io and OpenAI API keys.

3.  **Install Python dependencies:**
    ```bash
    uv install
    ```

4.  **Install Node.js dependencies:**
    ```bash
    cd frontend_OpenAI
    npm install
    cd ..
    ```

### Running the Application

- **FastAPI Server:**
  ```bash
  uvicorn src.main:app --reload
  ```

- **React Frontend:**
  ```bash
  npm run dev --prefix frontend_OpenAI
  ```

- **CLI:**
  ```bash
  python src.main.py
  ```

## Development

- **Linting:** `pylint` for Python and `eslint` for JavaScript.
- **Testing:** `pytest` for backend tests. Run with `uv run pytest tests/ -v`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.
