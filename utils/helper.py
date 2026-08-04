def get_image_placeholder(seed: str) -> str:
    """Returns a placeholder image URL based on a seed string."""
    # Using a fast dice bear avatar or placeholder image API
    # Since it's for restaurants, food related would be great, but a generic seed generates different images.
    formatted_seed = seed.replace(" ", "%20")
    return f"https://picsum.photos/seed/{formatted_seed}/400/250"

def format_currency(amount: float) -> str:
    return f"₹{amount:,.2f}"

def format_rating(rating: float) -> str:
    return f"{float(rating):.1f} ★"
