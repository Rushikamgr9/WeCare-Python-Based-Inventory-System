from datetime import datetime
from read_file import read_products
from write_file import write_products


def generate_invoice(transaction_type, name, items):
    VAT_NUMBER = "VAT No: 3021598743"  
    VAT_RATE = 0.13  
    now = datetime.now()
    timestamp = f"{now.year}{now.month:02d}{now.day:02d}_{now.hour:02d}{now.minute:02d}{now.second:02d}"
    filename = f"{transaction_type}_invoice_{name}_{timestamp}.txt"

    subtotal = 0

    for item in items:
        if transaction_type == "sales":
            qty = item['quantity']
            price = item['price']
            line_total = qty * price
        else:
            qty = item['qty']
            cost = item['cost']
            line_total = qty * cost
        subtotal += line_total
    
    # Calculate VAT and total
    vat_amount = subtotal * VAT_RATE
    total = subtotal + vat_amount
    
    with open(filename, "w") as file:
        file.write("========== WeCare Product Invoice ==========\n")
        file.write(f"{VAT_NUMBER}\n")
        if transaction_type == "sales":
            file.write(f"Customer Name: {name}\n")
        else:
            file.write(f"Vendor Name: {name}\n")

        formatted_date = f"{now.year}-{now.month:02d}-{now.day:02d} {now.hour:02d}:{now.minute:02d}:{now.second:02d}"
        file.write(f"Date: {formatted_date}\n")
        file.write("--------------------------------------------\n")

        if transaction_type == "sales":
            file.write("\nItems Sold:\n")
            for item in items:
                line_total = item["quantity"] * item["price"]
                file.write(f"- {item['name']} ({item['brand']}): {item['quantity']} + {item['free']} free @ Rs.{item['price']} each\n")
        else:
            file.write("\nItems Purchased:\n")
            for item in items:
                line_total = item["qty"] * item["cost"]
                file.write(f"- {item['name']} ({item['brand']}): {item['qty']} units @ Rs.{item['cost']} each\n")

        file.write("\n\n--------------------------------------------\n")
        file.write(f"Subtotal: Rs.{subtotal}\n")
        file.write(f"VAT ({VAT_RATE*100}%): Rs.{vat_amount}\n")
        file.write(f"Total Amount: Rs.{total}\n")
        file.write("============================================\n")

    print(f"Invoice saved as: {filename}")

def purchase_product():
    """
    Handles the purchasing and restocking of products in the WeCare system.

    This function:
    - Prompts the user for product name, brand, and quantity.
    - Checks if the product already exists in the inventory.
      - If it exists, the quantity is increased by the given amount.
      - If it does not exist, the function prompts the user for cost price and country,
        creates a new product entry, and adds it to the inventory.
    - Writes the updated product list back to the 'products.txt' file.
    - Prompts the user for the vendor name.
    - Generates and saves a purchase invoice containing product details.

    This function relies on:
    - read_products() from read_file.py to read product data.
    - write_products() from write_file.py to write updated product data.
    - generate_invoice() from invoice.py to generate a restocking invoice.
    """

    products = read_products()

    name = input("Enter product name: ")
    brand = input("Enter brand name: ")
    
    while True:
        try:
            qty = int(input("Enter quantity: "))
            if qty <= 0:
                print("Quantity must be a positive number.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a valid number for quantity.")

    found = False
    restocked_items = []

    for p in products:
        if p["name"].lower() == name.lower() and p["brand"].lower() == brand.lower():
            p["qty"] += qty
            cost = p["cost"] 
            found = True
            print("\nProduct found. Quantity is updated successfully.\n")
            break

    if not found:
        cost = int(input("Enter cost price: "))
        country = input("Enter country: ")
        new_product = {
            "name": name,
            "brand": brand,
            "qty": qty,
            "cost": cost,
            "country": country
        }
        products.append(new_product)
        print("\nNew product added successfully.\n")

    write_products(products)

    vendor_name = input("Enter vendor name: ")
    restocked_items.append({
        "name": name,
        "brand": brand,
        "qty": qty,
        "cost": cost
    })
    generate_invoice("purchase", vendor_name, restocked_items)


if __name__ == "__main__":
    purchase_product()


def sell_product():
    """
    Handles the sale of a product to a customer.

    Process:
    - Reads the current list of products from file.
    - Prompts the user to enter product name, brand, quantity to buy, and customer name.
    - Searches for the specified product in the inventory.
    - Applies a "Buy 3 Get 1 Free" policy by calculating the number of free items.
    - Checks if enough quantity is available (including free items).
    - If available:
        - Deducts the total items (bought + free) from stock.
        - Calculates the selling price with a 200% markup on cost.
        - Adds item details to a list for generating an invoice.
        - Updates the product list and writes it back to the file.
        - Generates and saves a VAT invoice with total (excluding free items).
    - If the product is not found or quantity is insufficient, appropriate messages are shown.

    Inputs:
    - Product name, brand name, quantity to buy, customer name (via user input)

    Output:
    - Console messages, updated stock, and generated sales invoice file
    """
    
    products = read_products()

    name = input("Enter product name: ")
    brand = input("Enter brand name: ")

    while True:
        try:
            buy_qty = int(input("Enter quantity to buy: "))
            
            if buy_qty <= 0:
                print("Quantity must be a positive number.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
 
    customer_name = input("Enter customer name: ")

    found = False
    sold_items = []  # To keep track of sold items for the invoice
    total_amount = 0 

    for product in products:
        if product["name"].lower() == name.lower() and product["brand"].lower() == brand.lower():
            free_items = buy_qty // 3
            total_items = buy_qty + free_items

            if product["qty"] >= total_items:
                selling_price = product["cost"] * 2  # 200% markup on cost
                amount_for_sold = buy_qty * selling_price
                product["qty"] -= total_items

                sold_items.append({
                    'name': product['name'],
                    'brand': product['brand'],
                    'quantity': buy_qty,
                    'free': free_items,
                    'price': selling_price
                })
                total_amount += amount_for_sold

                print(f"\nSold {buy_qty} items product with {free_items} free items.")
            else:
                print(f"\nNot enough stock. Available: {product['qty']} items (including free).")
            found = True
            break

    if not found:
        print("\nProduct not found.")

    write_products(products)

    if found:
        generate_invoice("sales", customer_name, sold_items)


if __name__ == "__main__":
    sell_product() 