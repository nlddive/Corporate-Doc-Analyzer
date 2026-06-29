# Corporate Document Analyzer & AI Assistant (RAG System)

A lightweight tool for indexing and analyzing corporate documents using retrieval-augmented generation (RAG). This project combines PDF processing, embedding storage, and an AI assistant interface to help users query and explore corporate documents.

## Features

- Process PDF documents for analysis
- Build searchable embeddings for document retrieval
- Provide AI-assisted answers with context from corporate documents
- Simple local setup with Streamlit for UI and ChromaDB for vector storage

## Requirements

- Python 3.10+ recommended
- `pypdf`
- `streamlit`
- `semantic-kernel`
- `chromadb`

## Installation

1. Clone this repository or open it locally.
2. Create and activate a Python virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

The current repository includes `core_logic.py` as the main processing module.

If a Streamlit app is available, run:

```powershell
streamlit run core_logic.py
```

Otherwise, use `core_logic.py` from your own script to:

- load PDFs
- create document embeddings
- query the vector store
- generate AI-assisted answers from retrieved document context

## Project Structure

- `core_logic.py` - main analysis and assistant logic
- `requirements.txt` - Python dependencies
- `README.md` - project overview and setup instructions

## Notes

- Update `core_logic.py` with your document ingestion and RAG workflow.
- Ensure document sources are accessible and compatible with `pypdf`.
- Customize the assistant prompt and embedding setup as needed.

## License

Use this repository and adapt it for internal corporate analysis workflows.
