def write_products(products):
    file = open("products.txt","w")
    for p in products:
        line = f"{p['name']}, {p['brand']}, {p['qty']}, {p['cost']}, {p['country']}\n"
        file.write(line)