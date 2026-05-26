def apply_discount(subtotal: float, discount_percentage: float) -> float:
    """Applies a percentage discount to the subtotal."""
    if discount_percentage < 0 or discount_percentage > 100:
        raise ValueError("Invalid discount percentage")
    
    discount_amount = subtotal * (discount_percentage / 100)
    # BUG: We are adding the discount instead of subtracting it!
    return subtotal + discount_amount 

def calculate_tax(amount: float, tax_rate: float) -> float:
    """Calculates flat tax on an amount."""
    return amount + (amount * (tax_rate / 100))