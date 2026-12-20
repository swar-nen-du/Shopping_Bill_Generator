# Project 7 — Shopping Bill Generator

**CS 393 (Python Lab)**

PYSQUAD SUPERSTORE is a terminal-based grocery checkout program. Shoppers select products by ID, review their cart and generate an itemized bill. The program displays each completed receipt and saves a copy locally. All prices and totals are in Indian rupees (Rs.).

## Objectives

- Use Python collections to represent a product catalog and a shopping cart.
- Validate user input and calculate discounts, GST and the final amount payable.
- Keep a receipt history across sessions and allow a retry if saving fails.

## Requirements and setup

Use Python 3. The program uses the standard library's `datetime` module and built-in file handling. No third-party packages are required.

Clone the repository with Git and run the program from its folder.

```bash
git clone https://github.com/swar-nen-du/Shopping_Bill_Generator.git
cd Shopping_Bill_Generator
python shopping_bill.py
```

If you downloaded the ZIP instead, extract it and open a terminal in the folder containing `shopping_bill.py`. Depending on your installation, you can also run `py shopping_bill.py` on Windows or `python3 shopping_bill.py` on macOS and Linux.

## Menu and features

| Option | What it does |
| --- | --- |
| 1. View products | Lists all ten groceries with IDs 101–110, package sizes and unit prices. |
| 2. Add item to cart | Displays the catalog and asks for a product ID and quantity. |
| 3. View cart | Shows each product's quantity, unit price and line amount, or an empty-cart message. |
| 4. Generate bill | Saves and displays a dated receipt, then clears the cart for the next purchase. |
| 5. Exit | Ends the session. Items left in the cart are discarded. |

Each addition accepts **1–100 units**. Selecting the same product again increases the quantity on its existing row. Enter **0** at either the ID or quantity prompt to cancel without changing the cart.

The program prompts again after a non-integer entry, an unknown ID or an out-of-range quantity. An invalid menu choice returns to the menu. An empty cart cannot generate a bill.

## Discount and GST

1. Multiply each unit price by its quantity and add the line amounts to get the subtotal.
2. Deduct **10%** if the subtotal is **Rs. 1,000 or more**. Smaller purchases receive no discount.
3. Calculate **5% GST** on the discounted amount. The program uses integer paise and rounds half a paisa up.
4. Add GST to the discounted amount to get the final payable amount.

The 5% GST rate is a simplified educational assumption for this project.

| Subtotal (Rs.) | Discount (Rs.) | GST (Rs.) | Final payable (Rs.) |
| ---: | ---: | ---: | ---: |
| 190.00 | 0.00 | 9.50 | 199.50 |
| 1,000.00 | 100.00 | 45.00 | 945.00 |
| 1,040.00 | 104.00 | 46.80 | 982.80 |

## Receipts and file handling

At checkout the program joins a list of formatted lines into a single receipt. It uses the computer's local date and time and opens `bills.txt` in UTF-8 append mode in the current working directory. The first successful checkout creates the file. Later receipts follow the existing ones, separated by a blank line.

After saving, the program prints the same receipt and clears the cart. If the file cannot be written, the program reports the error and keeps the cart. Resolve the file or folder problem and select option 4 again before exiting.

## Sample terminal session

Two bottles of olive oil at Rs. 520 each qualify for the discount. The catalog below shows all available products.

```text
======================================================
            Welcome to PYSQUAD SUPERSTORE!
======================================================

1. View products
2. Add item to cart
3. View cart
4. Generate bill
5. Exit
Enter your choice (1-5): 2

ID    Product                           Price
---------------------------------------------
101   Basmati Rice (5 kg)          Rs. 450.00
102   Sunflower Oil (1 L)          Rs. 165.00
103   Whole Wheat Flour (5 kg)     Rs. 240.00
104   Toor Dal (1 kg)              Rs. 155.00
105   Assam Tea Leaves (500 g)     Rs. 220.00
106   Filter Coffee Powder (250 g) Rs. 180.00
107   Brown Sugar (1 kg)           Rs.  95.00
108   Almonds (250 g)              Rs. 280.00
109   Olive Oil (500 ml)           Rs. 520.00
110   Organic Honey (500 g)        Rs. 310.00
Enter product ID (0 to cancel): 109
Enter quantity (0 to cancel): 2
Added 2 x Olive Oil (500 ml)

1. View products
2. Add item to cart
3. View cart
4. Generate bill
5. Exit
Enter your choice (1-5): 4

======================================================
                  PYSQUAD SUPERSTORE
Date: 2026-12-20  Time: 12:40:43
======================================================
Item                          Qty     Price     Amount
------------------------------------------------------
Olive Oil (500 ml)              2    520.00    1040.00
------------------------------------------------------
Subtotal                                       1040.00
Discount (10%)                                 -104.00
GST (5%)                                         46.80
======================================================
FINAL PAYABLE                                   982.80
======================================================

1. View products
2. Add item to cart
3. View cart
4. Generate bill
5. Exit
Enter your choice (1-5): 5
Thank you for visiting our shop! Please visit again.
```

## Python concepts demonstrated

- Dictionaries store products by ID and track quantities. Tuples pair names with unit prices.
- Functions, loops and conditionals handle the menu, selections and checkout.
- `try` and `except` handle invalid integers, file errors and interrupted input.
- Lists, `join()`, f-strings and `strftime()` format the cart and receipt.
- Integer division implements GST rounding. A `with` block closes the receipt file automatically.

## Repository structure

```text
Shopping_Bill_Generator/
├── .gitignore
├── LICENSE
├── README.md
└── shopping_bill.py
```

Git excludes the local receipt history (`bills.txt`) and Python cache directories (`__pycache__/`).

## Contributors

The [project history](https://github.com/swar-nen-du/Shopping_Bill_Generator/commits/main/) records these contributions.

- **[Swarnendu Mondal](https://github.com/swar-nen-du)** set up the repository, implemented the original product selection and cart validation, and integrated contributions.
- **[SuvamCodes](https://github.com/SuvamCodes)** updated the README and its contributor section.
- **[Vivek Sharma](https://github.com/viveksh01)** implemented itemized billing, discount and tax calculations, and the final payable amount.

## License

This project is distributed under the [MIT License](LICENSE).
