from pydantic import BaseModel
from typing import List, Optional

class PaperSection(BaseModel):
    name: str
    text: str

class ResearchPaper(BaseModel):
    paper_id: str
    title: str
    authors: List[str]
    abstract: str
    year: Optional[int]
    venue: Optional[str]
    sections: List[PaperSection]
