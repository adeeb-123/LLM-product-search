from app.services.recommendation_service import get_similar_products
from app.services.complementary_service import get_complementary_products
from app.services.popular_service import get_popular_products

def generate_recommendations(product, db):
    recommendations = []

    # 1️⃣ Similar products
    similar_ids = get_similar_products(str(product.id))
    recommendations.extend(similar_ids)

    # 2️⃣ Complementary products
    complementary = get_complementary_products(db, product.category)
    recommendations.extend([p.id for p in complementary])

    # 3️⃣ Fallback
    if len(recommendations) < 5:
        popular = get_popular_products(db, product.category)
        recommendations.extend([p.id for p in popular])

    return list(dict.fromkeys(recommendations))[:5]
