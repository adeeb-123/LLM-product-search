from sqlalchemy.orm import Session

from app.services.retriever import retrieve_relevant_products
from app.services.context_builder import build_product_context
from app.llm.prompt_templates import build_prompt
from app.llm.client import ask_llm

def run_rag_pipeline(question: str, db: Session) -> str:
    hits = retrieve_relevant_products(question)
    product_ids = [hit.id for hit in hits]

    if not product_ids:
        return "I don’t have enough information to answer that."

    context = build_product_context(db, product_ids)
    prompt = build_prompt(context, question)

    return ask_llm(prompt)
