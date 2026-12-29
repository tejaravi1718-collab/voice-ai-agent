import os
import sys
from functools import lru_cache
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from pydantic import BaseModel
from rules import asks_repair_cost

load_dotenv()

class Answer(BaseModel):
    found: bool
    answer: str

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Answer only from the context. Set found to false if the context does "
               "not give what was asked. A visit charge is not the repair cost. If a price "
               "is asked and that exact price is not listed, set found to false. "
               "Reply in the customer's language.\n\nContext:\n{context}"),
    ("human", "{question}"),
])

@lru_cache
def store():
    with open("faq.md", encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]
    model = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    return InMemoryVectorStore.from_texts(lines, HuggingFaceEmbeddings(model_name=model))

def answer_question(question):
    if asks_repair_cost(question):
        return Answer(found=False, answer="")
    try:
        docs = store().similarity_search(question, k=3)
        llm = ChatGroq(model=os.environ["GROQ_MODEL"], temperature=0)
        chain = PROMPT | llm.with_structured_output(Answer, method="json_schema", strict=True)
        return chain.with_retry(stop_after_attempt=2).invoke(
            {"context": "\n".join(d.page_content for d in docs), "question": question})
    except Exception as error:
        print("RAG failed:", error)
        return Answer(found=False, answer="")

if __name__ == "__main__":
    print(answer_question(sys.argv[1]))