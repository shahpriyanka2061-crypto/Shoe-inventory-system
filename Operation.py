from write import update_stock, write_invoice

# ================= DISPLAY STOCK (TABLE) ==================
def display_stock(stock):
    if not stock:
        print("No stock available.")
        return

    headers = ["ID", "Shoe Type", "Brand", "Quantity", "Price", "Origin"]

    rows = [[item_id] + details for item_id, details in stock.items()]
    all_data = [headers] + rows
    col_widths = [max(len(str(row[i])) for row in all_data) for i in range(len(headers))]

    print("=" * (sum(col_widths) + len(col_widths) * 5))
    header_row = " | ".join(str(headers[i]).ljust(col_widths[i]) for i in range(len(headers)))
    print(header_row)
    print("-" * (sum(col_widths) + len(col_widths) * 5))

    for row in rows:
        print(" | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(headers))))

    print("=" * (sum(col_widths) + len(col_widths) * 5))


# ================= SELL ITEM ==================
def sell_item(stock):
    transactions = []
    total_amount = 0.0

    while True:
        item_id = input("Enter shoe ID to sell: ")
        if item_id not in stock:
            print("Invalid ID, try again.")
            continue

        try:
            quantity = int(input("Enter quantity to sell: "))
        except ValueError:
            print("Quantity must be a number.")
            continue

        available = int(stock[item_id][2])
        if quantity <= 0 or quantity > available:
            print("Invalid quantity, try again.")
            continue

        price = float(stock[item_id][3])
        origin = stock[item_id][4].lower()
        amount = quantity * price

        # Apply discount
        discount = 0
        if quantity > 10:
            if origin == "domestic":
                discount = 0.07 * amount
            elif origin == "international":
                discount = 0.05 * amount

        final_amount = amount - discount
        total_amount += final_amount

        stock[item_id][2] = str(available - quantity)

        transactions.append({
            "Shoe Type": stock[item_id][0],
            "Brand": stock[item_id][1],
            "Quantity Sold": quantity,
            "Price per Unit": price,
            "Discount": f"Rs.{discount:.2f}",
            "Final Amount": f"Rs.{final_amount:.2f}"
        })

        more = input("Sell more items? (yes/no): ").lower()
        if more != "yes":
            break

    if transactions:
        write_invoice("sale", transactions, total_amount)
        update_stock(stock)


# ================= PURCHASE ITEM ==================
def purchase_item(stock):
    transactions = []
    total_amount = 0.0

    while True:
        item_id = input("Enter shoe ID to purchase: ")
        if item_id not in stock:
            print("Invalid ID, try again.")
            continue

        try:
            quantity = int(input("Enter quantity to purchase: "))
        except ValueError:
            print("Quantity must be a number.")
            continue

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            continue

        current_quantity = int(stock[item_id][2])
        new_quantity = current_quantity + quantity
        stock[item_id][2] = str(new_quantity)

        price = float(stock[item_id][3])
        amount = quantity * price
        total_amount += amount

        transactions.append({
            "Shoe Type": stock[item_id][0],
            "Brand": stock[item_id][1],
            "Quantity Purchased": quantity,
            "Price per Unit": price,
            "Total Amount": f"Rs.{amount:.2f}"
        })

        more = input("Purchase more items? (yes/no): ").lower()
        if more != "yes":
            break

    if transactions:
        write_invoice("purchase", transactions, total_amount)
        update_stock(stock)

            
