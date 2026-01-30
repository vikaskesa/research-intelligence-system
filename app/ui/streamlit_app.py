import streamlit as st
from ingestion.pdf_ingestor import PDFIngestor
from indexing.faiss_store import FaissVectorStore
from models.schemas import ResearchPaper
from rag.qa_engine import answer_question
from pathlib import Path

def run_ui():
    st.set_page_config(page_title="Research Paper Analyzer")
    st.title("📚 Research Paper Intelligence System (GROQ)")

    uploaded_files = st.file_uploader(
        "Upload 3 research papers (PDF)",
        type="pdf",
        accept_multiple_files=True
    )

    if uploaded_files and len(uploaded_files) == 3:
        papers = []
        ingestor = PDFIngestor()

        for idx, file in enumerate(uploaded_files, start=1):
            path = Path(f"data/pdfs/paper_{idx}.pdf")
            path.parent.mkdir(parents=True, exist_ok=True)

            with open(path, "wb") as f:
                f.write(file.read())

            sections = ingestor.extract_sections(str(path))

            papers.append(
                ResearchPaper(
                    paper_id=f"P{idx}",
                    title=file.name,
                    authors=["Unknown"],
                    abstract="",
                    year=2025,
                    venue="",
                    sections=sections,
                )
            )

        store = FaissVectorStore()
        store.build_index(papers)

        question = st.text_input("Ask a cross-paper research question")

        if question:
            answer = answer_question(store, question)
            st.subheader("Answer")
            st.write(answer)
