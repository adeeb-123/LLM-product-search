from app.services.search_service import semantic_vector_search

def retrieve_relevant_products(question: str, limit: int = 5):
    hits = semantic_vector_search(question, limit)
    return hits
