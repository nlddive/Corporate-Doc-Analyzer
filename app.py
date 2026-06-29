import streamlit as st
import io
from pypdf import PdfReader
from core_logic import split_text_into_chunks, get_ai_response

# 1. Page Configuration
st.set_page_config(
    page_title="Corporate Document Analyzer", 
    page_icon=":bar_chart:", 
    layout="wide"
)

st.title("Corporate Document Analyzer")

# 2. Layout Columns
left_column, right_column = st.columns(2)

# Fix: Use Streamlit Session State to keep text in memory across UI clicks
if "document_text" not in st.session_state:
    st.session_state.document_text = None

# 3. Left Column: File Upload & Preview
with left_column:
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    
    if uploaded_file is not None:
        try:
            # Fix: Read the Streamlit file buffer directly using io.BytesIO
            pdf_stream = io.BytesIO(uploaded_file.read())
            reader = PdfReader(pdf_stream)
            
            full_text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    full_text += page_text + "\n"
            
            st.session_state.document_text = full_text
            
            st.write(f"Extracted {len(st.session_state.document_text)} characters from the PDF.")
            st.subheader("Preview of the extracted text:")
            st.text_area("Extracted Text", st.session_state.document_text[:1000] + "...", height=200)
        except Exception as e:
            st.error(f"Failed to parse PDF: {e}")
    else:
        st.session_state.document_text = None
        st.info("Upload a PDF file to analyze.")

# 4. Right Column: AI Assistant
with right_column:
    st.subheader("AI Assistant")
    user_question = st.text_input("Ask a question about the document:")
    
    if user_question:
        if st.session_state.document_text is not None:
            st.write(f"**User Question:** {user_question}")
            
            with st.spinner("Processing your question..."):
                # Optimization: Utilize your chunking logic to prevent model crashes
                chunks = split_text_into_chunks(st.session_state.document_text)
                
                # Semantic Kernel Pattern: Merge relevant chunks as context (or first 3 chunks for testing)
                relevant_context = "\n".join(chunks[:3]) 
                
                ai_response = get_ai_response(relevant_context, user_question)
                
            st.subheader("AI Response:")
            st.write(ai_response)
        else:
            st.warning("Please upload a PDF document first before asking questions.")
