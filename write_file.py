def write_products(products):
    """
    Writes the list of product dictionaries to the 'products.txt' file.

    Each product in the list should be a dictionary containing the following keys:
    - 'name': Name of the product (str)
    - 'brand': Brand of the product (str)
    - 'qty': Quantity in stock (int)
    - 'cost': Cost price of the product (float or int)
    - 'country': Country of origin (str)

    Args:
        products (list of dict): A list of product dictionaries to be written to the file.
    """
    file = open("products.txt","w")
    for p in products:
        line = f"{p['name']}, {p['brand']}, {p['qty']}, {p['cost']}, {p['country']}\n"
        file.write(line)