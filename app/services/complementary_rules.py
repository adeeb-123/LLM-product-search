CATEGORY_MAP = {
    "Footwear": ["Socks", "Accessories"],
    "Outdoor": ["Backpacks", "Rain Covers"],
    "Electronics": ["Chargers", "Cables"]
}

def get_complementary_categories(category: str):
    return CATEGORY_MAP.get(category, [])
