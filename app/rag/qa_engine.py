from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from config import settings

PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a research analyst.

Using ONLY the information from the documents,
answer the question. If information is missing,
say "Not found in documents."

Context:
{context}

Question:
{question}

Answer:
"""
)

def answer_question(store, question: str):
    docs = store.search(question)
    if not docs:
        return "Not found in documents."

    context = "\n\n".join(d.page_content for d in docs)

    llm = ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model_name=settings.LLM_MODEL,
        temperature=0,
    )

    return llm.invoke(
        PROMPT.format(context=context, question=question)
    ).content
