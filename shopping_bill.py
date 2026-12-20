# Shopping Bill Generator - Project 7
from datetime import datetime

# Configuration
STORE_NAME = "PYSQUAD SUPERSTORE"
DISCOUNT_LIMIT = 1000
DISCOUNT_PERCENT = 10
GST_PERCENT = 5
BORDER = "=" * 54
MENU = "\n1. View products\n2. Add item to cart\n3. View cart\n4. Generate bill\n5. Exit"

# Product Catalog
PRODUCTS = {
    101: ("Basmati Rice (5 kg)", 450),
    102: ("Sunflower Oil (1 L)", 165),
    103: ("Whole Wheat Flour (5 kg)", 240),
    104: ("Toor Dal (1 kg)", 155),
    105: ("Assam Tea Leaves (500 g)", 220),
    106: ("Filter Coffee Powder (250 g)", 180),
    107: ("Brown Sugar (1 kg)", 95),
    108: ("Almonds (250 g)", 280),
    109: ("Olive Oil (500 ml)", 520),
    110: ("Organic Honey (500 g)", 310),
}

# Input Handling
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error: please enter a whole number.")

def show_products():
    print(f"\n{'ID':<5} {'Product':<28} {'Price':>10}")
    print("-" * 45)
    for product_id, (name, price) in PRODUCTS.items():
        print(f"{product_id:<5} {name:<28} Rs.{price:>7.2f}")

def get_selection(label, options, error):
    while True:
        value = get_int(f"Enter {label} (0 to cancel): ")
        if value == 0 or value in options:
            return value
        print(error)

# Shopping Cart
def add_item(cart):
    show_products()
    product_id = get_selection("product ID", PRODUCTS, "Error: no such product ID.")
    if product_id == 0:
        return
    quantity_error = "Error: quantity must be 1 to 100, or 0 to cancel."
    quantity = get_selection("quantity", range(1, 101), quantity_error)
    if quantity == 0:
        return
    cart[product_id] = cart.get(product_id, 0) + quantity
    print(f"Added {quantity} x {PRODUCTS[product_id][0]}")

def cart_table(cart):
    if not cart:
        return "Your cart is empty.", 0
    header = f"{'Item':<28} {'Qty':>4} {'Price':>9} {'Amount':>10}"
    lines = [header, "-" * 54]
    subtotal = 0
    for product_id, quantity in cart.items():
        name, price = PRODUCTS[product_id]
        amount = price * quantity
        lines.append(f"{name:<28} {quantity:>4} {price:>9.2f} {amount:>10.2f}")
        subtotal += amount
    lines.append("-" * 54)
    return "\n".join(lines), subtotal

# Bill Generation
def amount_line(label, paise):
    return f"{label:<43} {paise / 100:>10.2f}"

def print_bill(cart):
    if not cart:
        print("\nYour cart is empty. Add items first.")
        return

    table, subtotal = cart_table(cart)
    discount_rate = DISCOUNT_PERCENT if subtotal >= DISCOUNT_LIMIT else 0
    subtotal_paise = subtotal * 100
    discount_paise = subtotal_paise * discount_rate // 100
    taxable_paise = subtotal_paise - discount_paise
    gst_paise = (taxable_paise * GST_PERCENT + 50) // 100

    timestamp = datetime.now().strftime("Date: %Y-%m-%d  Time: %H:%M:%S")
    lines = [
        BORDER, STORE_NAME.center(54), timestamp, BORDER, table,
        amount_line("Subtotal", subtotal_paise),
        amount_line(f"Discount ({discount_rate}%)", -discount_paise),
        amount_line(f"GST ({GST_PERCENT}%)", gst_paise),
        BORDER, amount_line("FINAL PAYABLE", taxable_paise + gst_paise), BORDER,
    ]
    receipt = "\n".join(lines)
    try:
        with open("bills.txt", "a", encoding="utf-8") as file:
            file.write(receipt + "\n\n")
    except OSError as error:
        print(f"Could not save bill: {error}\nYour cart is unchanged. Please try again.")
        return
    print("\n" + receipt)
    cart.clear()

# Main Program
def main():
    cart = {}
    print(BORDER, f"Welcome to {STORE_NAME}!".center(54), BORDER, sep="\n")
    while True:
        print(MENU)
        choice = get_int("Enter your choice (1-5): ")
        if choice == 1:
            show_products()
        elif choice == 2:
            add_item(cart)
        elif choice == 3:
            table, _ = cart_table(cart)
            print(table)
        elif choice == 4:
            print_bill(cart)
        elif choice == 5:
            break
        else:
            print("Error: choose a number from 1 to 5.")

try:
    main()
except (KeyboardInterrupt, EOFError):
    print()
print("Thank you for visiting our shop! Please visit again.")
