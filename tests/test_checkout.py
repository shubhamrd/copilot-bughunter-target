from src.services.checkout_service import process_cart

def test_process_cart_standard_checkout():
    cart = [
        {"name": "Laptop", "price": 1000.00, "quantity": 1},
        {"name": "Mouse", "price": 50.00, "quantity": 2}
    ]
    # Subtotal: $1100.00
    # 10% Discount: -$110.00 (New total: $990.00)
    # 5% Tax on $990: +$49.50
    # Expected Final Total: $1039.50
    
    final_price = process_cart(cart, discount_pct=10.0, tax_rate=5.0)
    assert final_price == 1039.50, f"Expected checkout total to be $1039.50, got {final_price}"

def test_process_cart_no_discount():
    cart = [{"name": "Keyboard", "price": 100.00, "quantity": 1}]
    # Subtotal: $100.00
    # 0% Discount
    # 8% Tax
    # Expected Final Total: $108.00
    
    final_price = process_cart(cart, discount_pct=0.0, tax_rate=8.0)
    assert final_price == 108.00