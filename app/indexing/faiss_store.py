from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from config import settings

class FaissVectorStore:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )
        self.store = None

    def build_index(self, papers):
        docs = []
        for paper in papers:
            for section in paper.sections:
                docs.append(
                    Document(
                        page_content=section.text,
                        metadata={
                            "paper_id": paper.paper_id,
                            "title": paper.title,
                            "section": section.name
                        }
                    )
                )
        self.store = FAISS.from_documents(docs, self.embeddings)

    def search(self, query, top_k=5):
        return self.store.similarity_search(query, k=top_k)
