def read_products():
    """
    Reads product data from 'products.txt' file.

    Each line in the file is expected to be in the format:
    name, brand, qty, cost, country

    Returns:
        list of dict: A list where each dictionary represents a product with
                      keys 'name', 'brand', 'qty', 'cost', and 'country'.
    """
    products = []

    file = open("products.txt", "r")
    lines = file.readlines()  
    for i in range(len(lines)):
        parts = lines[i].strip().split(", ")
        product = {
            "name": parts[0],
            "brand": parts[1],
            "qty": int(parts[2]),
            "cost": int(parts[3]),
            "country": parts[4]
        }
        products.append(product)

    return products

def display_products():
    """
    Displays all products read from the 'products.txt' file in a formatted table.

    Uses the read_products function to retrieve product data and prints
    each product's name, brand, quantity, cost, and country in aligned columns.
    """
    products = read_products()

    print("\nAvailable Products:\n")
    print(f"{'Product':<15} {'Brand':<15} {'Quantity':<15} {'Cost Price':<15} {'Country':<15}")
    print("----------------------------------------------------------------------------------")

    for p in products:
        print(f"{p['name']:<15} {p['brand']:<15} {p['qty']:<15} Rs.{p['cost']:<15} {p['country']:<15}")

if __name__ == "__main__":
    display_products()