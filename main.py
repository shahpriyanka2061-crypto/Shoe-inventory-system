from read import read_stock
from Operation import display_stock, sell_item, purchase_item

def main():
    stock = read_stock()
    if not stock:
        return

    while True:
        print("\n")
        print("=" * 85)
        print("\t \t \t \t \t Shoes Inventory System ")
        print("=" * 85)
        print("\n")
    
        print("1. Display Inventory")
        print("2. Sell Shoes")
        print("3. Purchase Shoes")
        print("4. Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input, please enter a number.")
            continue

        if choice == 1:
            display_stock(stock)
        elif choice == 2:
            sell_item(stock)
        elif choice == 3:
            purchase_item(stock)
        elif choice == 4:
            print("Exiting system. Thank you!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
