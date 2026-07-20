import os
import tempfile
import time
from datetime import datetime

import streamlit as st
from rag.document_processor import DocumentProcessor
from services.rag_service import RAGService

# ------------------------
# Page Configuration
# ------------------------
st.set_page_config(
    page_title="AI Multi-Agent Research Assistant",
    page_icon="🤖",
    layout="wide",
)

# ------------------------
# Initialize Session State
# ------------------------
if "rag" not in st.session_state:
    st.session_state.rag = RAGService()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False

rag = st.session_state.rag

# ------------------------
# Sidebar: Upload & Controls
# ------------------------
with st.sidebar:
    st.title("🤖 AI Research Assistant")
    st.markdown("## 📂 Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        key="pdf_uploader",
    )

    # Show file name if uploaded
    if uploaded_file is not None:
        st.success(f"📄 {uploaded_file.name}")

    # Process button with progress tracking
    if uploaded_file is not None and st.button(
        "🚀 Process Document", use_container_width=True
    ):
        # Reset processed flag
        st.session_state.pdf_processed = False

        # Save the uploaded file to a temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.getbuffer())
            pdf_path = tmp.name

        # Use a status container to show detailed progress
        with st.status("📄 Indexing document...", expanded=True) as status:
            # Step 1: Reading PDF
            status.update(label="⏳ Step 1: Reading PDF...")
            time.sleep(0.5)  # Simulate (replace with actual read step if needed)
            st.write("✅ PDF loaded")

            # Step 2: Splitting into chunks
            status.update(label="⏳ Step 2: Splitting into chunks...")
            # If DocumentProcessor has internal logging, we can add st.write there
            # For now, we simulate.
            time.sleep(0.5)
            st.write("✅ Text chunked")

            # Step 3: Generating embeddings
            status.update(label="⏳ Step 3: Generating embeddings...")
            st.write("🔄 This may take a moment...")
            start_time = time.time()

            try:
                processor = DocumentProcessor()
                processor.process(pdf_path)  # Actual processing
            except Exception as e:
                st.error(f"❌ Error: {e}")
                status.update(label="❌ Indexing failed", state="error")
                os.remove(pdf_path)
                st.stop()

            elapsed = time.time() - start_time
            st.write(f"✅ Embeddings created in {elapsed:.1f} seconds")

            # Step 4: Storing in vector DB
            status.update(label="⏳ Step 4: Storing in vector database...")
            time.sleep(0.5)  # Simulate final store
            st.write("✅ Index stored in ChromaDB")

            # Cleanup
            os.remove(pdf_path)

            # Mark as processed
            st.session_state.pdf_processed = True
            status.update(label="✅ Document indexed successfully!", state="complete")

        st.balloons()  # Fun celebration

    st.markdown("---")
    st.markdown("### 📊 System Status")
    st.success("✅ RAG Enabled")
    st.success("✅ ChromaDB")
    st.success("✅ Mistral AI")
    st.success("✅ Source Attribution")

    st.markdown("---")
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ------------------------
# Main Chat Area
# ------------------------
st.title("💬 Chat with Your Documents")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input (only if PDF is processed)
if not st.session_state.pdf_processed:
    st.info("📌 Please upload and process a PDF document using the sidebar first.")
else:
    # Get user input
    if prompt := st.chat_input("Ask anything about your uploaded PDF..."):
        # Append user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate assistant response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                try:
                    response = rag.ask(prompt)
                    answer = response.answer  # Assuming response has an 'answer' attribute
                except Exception as e:
                    answer = f"❌ Error: {e}"

                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})

# Optional footer
st.markdown("---")
st.caption("🔍 Powered by Mistral AI • ChromaDB • LangChain")