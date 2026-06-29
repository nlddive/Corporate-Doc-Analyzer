# Corporate Document Analyzer & AI Assistant (RAG)

An intelligent, local multi-agent document analysis dashboard built using **Streamlit**, **pypdf**, and **Ollama**. This application enables users to upload complex PDF documents, extract text data, and perform targeted, localized smart retrieval context checking using Microsoft's **Phi-3** Small Language Model (SLM).

## Features
- **Local Privacy**: Runs 100% locally on your machine via Ollama (No API keys or cloud exposure).
- **Smart Chunk Retrieval**: Dynamically parses documents into overlapping semantic chunks and matches context matching scores to prevent context window overflow.
- **Dual-Column Layout**: Preview extracted source text on the left while talking to your AI Assistant on the right.

## Tech Stack
- **Frontend/UI**: Streamlit
- **PDF Parser**: pypdf
- **Local Inference Engine**: Ollama
- **AI Model**: Phi-3 (3.8B parameters, 128k context window support)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Corporate-Doc-Analyzer
   ```

2. **Download and run Phi-3 locally:**
   Make sure [Ollama](https://ollama.com) is installed on your system, then pull the model using your terminal:
   ```bash
   ollama run phi3
   ```
   *(Type `/bye` once the model has successfully downloaded to return to your normal terminal).*

3. **Install Python dependencies:**
   ```bash
   py -m pip install streamlit pypdf ollama
   ```

## Usage

Launch the intelligent dashboard web server directly using your Python launcher:
```bash
py -m streamlit run app.py
```

Upload your target `.pdf` file in the left panel and start querying your documents directly inside the AI Assistant tab!

