import re
from langchain_community.document_loaders import PyPDFLoader
from models.schemas import PaperSection


SECTION_HEADERS = [
    "abstract",
    "introduction",
    "method",
    "methodology",
    "results",
    "conclusion",
    "references",
]


class PDFIngestor:
    def extract_sections(self, pdf_path: str):
        loader = PyPDFLoader(pdf_path)
        pages = loader.load()
        full_text = " ".join(p.page_content for p in pages).lower()

        sections = []
        for header in SECTION_HEADERS:
            pattern = rf"{header}\n(.*?)(?=\n[a-z ]+\n|$)"
            match = re.search(pattern, full_text, re.DOTALL)
            if match:
                sections.append(
                    PaperSection(
                        name=header.capitalize(),
                        text=match.group(1).strip(),
                    )
                )
        return sections
