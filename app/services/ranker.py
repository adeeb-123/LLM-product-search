from datetime import datetime

def recency_score(created_at):
    days_old = (datetime.utcnow() - created_at).days
    return max(0, 1 - days_old / 365)

def rank_products(vector_hits, products):
    product_map = {str(p.id): p for p in products}

    ranked = []
    for hit in vector_hits:
        product = product_map.get(hit.id)
        if not product:
            continue

        score = (
            0.7 * hit.score +
            0.2 * product.rating +
            0.1 * recency_score(product.created_at)
        )

        ranked.append((product, score))

    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked
