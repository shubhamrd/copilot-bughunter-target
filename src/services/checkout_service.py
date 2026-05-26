from src.utils.math_utils import apply_discount, calculate_tax

def process_cart(cart_items: list[dict], discount_pct: float, tax_rate: float) -> float:
    """Processes a list of item dictionaries to get the final checkout price."""
    subtotal = sum(item.get('price', 0) * item.get('quantity', 1) for item in cart_items)
    
    discounted_total = apply_discount(subtotal, discount_pct)
    final_total = calculate_tax(discounted_total, tax_rate)
    
    return round(final_total, 2)