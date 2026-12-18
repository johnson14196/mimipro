"""Streamlit interface for the PDF-to-Study Notes Generator."""
import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from ai_generator import generate_material
from pdf_processor import chunk_text, extract_pdf_text

load_dotenv()
st.set_page_config(page_title="PDF-to-Study Notes Generator", page_icon="📚", layout="wide")
st.title("📚 PDF-to-Study Notes Generator")
st.write("Upload a text-based study PDF and create source-grounded revision materials.")

uploaded = st.file_uploader("Choose a PDF", type=["pdf"])
task = st.selectbox("What would you like to generate?", ["Study notes", "Short summary", "Important questions", "Flashcards"])
if uploaded:
    if st.button("Generate study material", type="primary"):
        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded.getvalue())
                temp_path = Path(tmp.name)
            with st.spinner("Reading your PDF..."):
                source = extract_pdf_text(temp_path)
                chunks = chunk_text(source)
            st.success(f"Extracted text and created {len(chunks)} chunk(s).")
            outputs = []
            progress = st.progress(0)
            for index, chunk in enumerate(chunks, start=1):
                outputs.append(generate_material(chunk, task))
                progress.progress(index / len(chunks))
            result = "\n\n---\n\n".join(outputs)
            st.subheader(task)
            st.markdown(result)
            st.download_button("Download as Markdown", result, file_name="study_material.md", mime="text/markdown")
            st.caption("Review all generated content against the original PDF before studying or sharing it.")
        except Exception as exc:
            st.error(str(exc))
        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink()
else:
    st.info("Upload a PDF to begin. This version supports selectable PDF text; scanned PDFs require OCR.")

with st.expander("Privacy and limitations"):
    st.write("Extracted document text is sent to the configured AI provider for generation. Do not upload confidential or sensitive documents. Check the provider's data settings and your institution's rules. AI output can contain errors; verify it against the source.")
