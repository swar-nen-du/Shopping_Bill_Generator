DISCOUNT_LIMIT = 1000   # discount if subtotal >= Rs.1000
DISCOUNT_RATE = 10      # 10% discount
TAX_RATE = 5            # 5% tax

# 1. Product list
products = {
    1: ("Rice (1kg)", 60),
    2: ("Sugar (1kg)", 45),
    3: ("Milk (1L)", 30),
    4: ("Biscuits", 20),
    5: ("Soap", 35),
}

# 2. Display products
print("======= PRODUCT LIST =======")
print("No  Product        Price")
for no, (name, price) in products.items():
    print(f"{no:<3} {name:<14} Rs.{price:.2f}")

# 3. Select product and quantity (with validation)
cart = {}
while True:
    choice = input("\nEnter product number (0 to finish): ")
    if choice == "0":
        break
    if not choice.isdigit() or int(choice) not in products:
        print("Invalid product!")
        continue
    qty = input("Enter quantity: ")
    if not qty.isdigit() or int(qty) <= 0:
        print("Invalid quantity!")
        continue
    cart[int(choice)] = cart.get(int(choice), 0) + int(qty)

if not cart:
    print("\nNo items purchased.")
    raise SystemExit

# 4. Item-wise amount and subtotal
print("\n============== BILL ==============")
print(f"{'Product':<14} {'Qty':>3} {'Price':>7} {'Amount':>9}")
print("----------------------------------")
subtotal = 0
for no, qty in cart.items():
    name, price = products[no]
    amount = qty * price
    subtotal += amount
    print(f"{name:<14} {qty:>3} {price:>7.2f} {amount:>9.2f}")

# 5. Discount, tax, final amount
discount = subtotal * DISCOUNT_RATE / 100 if subtotal >= DISCOUNT_LIMIT else 0
tax = (subtotal - discount) * TAX_RATE / 100
total = subtotal - discount + tax

# 6. Final bill
print("----------------------------------")
print(f"{'Subtotal':<16}: Rs.{subtotal:>9.2f}")
print(f"{'Discount (' + str(DISCOUNT_RATE) + '%)':<16}: Rs.{discount:>9.2f}")
print(f"{'Tax (' + str(TAX_RATE) + '%)':<16}: Rs.{tax:>9.2f}")
print("----------------------------------")
print(f"{'FINAL PAYABLE':<16}: Rs.{total:>9.2f}")
print("==================================")
