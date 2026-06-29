from pypdf import PdfReader
import ollama

def get_ai_response(context, question):
    """Sends the document context and user question to the local Phi-3 model."""
    prompt = f"Context: {context}\n\nQuestion: {question}"
    
    print("--> Sending request to Ollama model, waiting for response...") 
    
    try:
        # Changed 'phi-3' to 'phi3' for Ollama compatibility
        response = ollama.chat(model='phi3', messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ])
        print("--> Ollama successfully generated the response!")
        return response['message']['content']
    except Exception as e:
        print(f"--> Ollama error: {e}")
        return f"An error occurred while generating model response: {e}"

def extract_text_from_pdf(pdf_path):
    """Open a PDF file and extract its text content page by page."""
    try:
        reader = PdfReader(pdf_path)
        full_text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                full_text += page_text + "\n"
        return full_text
    except Exception as e:
        print(f"--> PDF Extraction error: {e}")
        return ""

def split_text_into_chunks(text, chunk_size=1000, chunk_overlap=200):
    """Split the text into overlapping chunks to preserve semantic context."""
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - chunk_overlap
    return chunks
