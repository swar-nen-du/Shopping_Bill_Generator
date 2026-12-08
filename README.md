# Shopping_Bill_Generator

A Python console application that generates itemized shopping bills with product selection, quantity validation, a 10% discount on purchases of Rs. 1,000 or more, and 5% tax.

This project was created for **CS 393 – Project 7**.

## Features

- Displays a list of available products with their prices
- Accepts product numbers and quantities from the user
- Validates product numbers and quantities
- Allows the same product to be selected multiple times
- Calculates item-wise amounts and the subtotal
- Applies a 10% discount when the subtotal is Rs. 1,000 or more
- Applies 5% tax on the amount after discount
- Prints a formatted, itemized final bill
- Shows the final payable amount

## Products Available

| No. | Product       | Price    |
|----:|---------------|---------:|
| 1   | Rice (1 kg)   | Rs. 60.00 |
| 2   | Sugar (1 kg)  | Rs. 45.00 |
| 3   | Milk (1 L)    | Rs. 30.00 |
| 4   | Biscuits      | Rs. 20.00 |
| 5   | Soap          | Rs. 35.00 |

## How It Works

1. The program displays the available product list.
2. The user enters a product number.
3. The user enters the required quantity.
4. The selected product and quantity are stored in the cart.
5. The user can add multiple products.
6. Entering `0` finishes the selection process.
7. The program calculates the subtotal, discount, tax, and final payable amount.
8. The final itemized bill is displayed.

## Discount and Tax Rules

- A **10% discount** is applied only when the subtotal is **Rs. 1,000 or more**.
- If the subtotal is below Rs. 1,000, no discount is applied.
- A **5% tax** is calculated on the subtotal after applying the discount.
- The final payable amount is calculated as:

```text
Final Payable Amount = Subtotal - Discount + Tax
```

## Requirements

- Python 3.x

No external libraries or packages are required.

## How to Run

1. Clone this repository:

```bash
git clone [https://github.com/swar-nen-du/Shopping_Bill_Generator.git](https://github.com/swar-nen-du/Shopping_Bill_Generator.git)
```

2. Navigate to the project folder:

```bash
cd Shopping_Bill_Generator
```

3. Run the program:

```bash
python shopping_bill_generator.py
```

> Replace `shopping_bill_generator.py` with the actual name of your Python file if it is different.

## Sample Output

```text
======= PRODUCT LIST =======
No  Product        Price
1   Rice (1kg)     Rs.60.00
2   Sugar (1kg)    Rs.45.00
3   Milk (1L)      Rs.30.00
4   Biscuits       Rs.20.00
5   Soap           Rs.35.00

Enter product number (0 to finish): 1
Enter quantity: 3

Enter product number (0 to finish): 2
Enter quantity: 2

Enter product number (0 to finish): 0

============== BILL ==============
Product        Qty   Price    Amount
----------------------------------
Rice (1kg)       3   60.00    180.00
Sugar (1kg)      2   45.00     90.00
----------------------------------
Subtotal        : Rs.   270.00
Discount (10%)  : Rs.     0.00
Tax (5%)        : Rs.    13.50
----------------------------------
FINAL PAYABLE   : Rs.   283.50
==================================
```

In this example, the subtotal is Rs. 270.00, which is below the Rs. 1,000 discount limit. Therefore, no discount is applied. The 5% tax is calculated on Rs. 270.00, giving a final payable amount of Rs. 283.50.

## Input Validation

The program handles the following invalid inputs:

- Non-numeric product numbers
- Product numbers that do not exist
- Non-numeric quantities
- Zero or negative quantities

## Project Structure

```text
Shopping_Bill_Generator/
│
├── shopping_bill_generator.py
└── README.md
``'
## Author

- **GitHub:**
 [swar-nen-du](https://github.com/swar-nen-du)
[SuvamCodes(https://github.com/SuvamCodes)
