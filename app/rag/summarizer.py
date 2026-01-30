from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from config import settings

llm = ChatGroq(
    groq_api_key=settings.GROQ_API_KEY,
    model_name=settings.LLM_MODEL,
    temperature=0
)

SUMMARY_PROMPT = PromptTemplate(
    input_variables=["content"],
    template="""
Summarize the paper using:
- Problem
- Approach
- Contributions
- Results
- Limitations

Paper:
{content}
"""
)

def summarize(content: str):
    return llm.invoke(
        SUMMARY_PROMPT.format(content=content)
    ).content
