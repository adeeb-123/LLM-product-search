def build_embedding_text(product) -> str:
    return f"""
    Product: {product.title}
    Category: {product.category}
    Brand: {product.brand}
    Description: {product.description}
    """
