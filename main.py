from read_file import display_products
from Operation import purchase_product, sell_product

def main():
    while True:
        print("\n====== WeCare Product Management ======")
        print("1. Show all products")
        print("2. Purchase the product")
        print("3. Sell the product")
        print("4. Exit")

        try:
            option = int(input("Enter your choice (1-4): "))
            if option == 1:
                display_products()
            elif option == 2:
                purchase_product()
            elif option == 3:
                sell_product()
            elif option == 4:
                print("Thank you for choosing WeCare.")
                break
            else:
                print("Invalid choice. Please enter a number 1, 2, 3, or 4.")
        except ValueError:
            print("Invalid input. Please enter a number (1-4).")

if __name__ == "__main__":
    main()



    
