from datetime import datetime

# ================= WRITE STOCK ==================
def update_stock(stock, file_path="shoe.txt"):
    try:
        with open(file_path, "w") as file:
            for item_id, details in stock.items():
                file.write(",".join([item_id] + details) + "\n")
    except Exception:
        print("Error while updating stock file.")


# ================= WRITE INVOICE ==================
def write_invoice(transaction_type, transactions, total_amount):
    filename = f"{transaction_type}_invoice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as file:
        file.write(f"{transaction_type.title()} Invoice\n")
        file.write("Date and Time: {}\n\n".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        for detail in transactions:
            for key, value in detail.items():
                file.write(f"{key}: {value}\n")
            file.write("\n")
        file.write(f"Total Amount: Rs.{total_amount:.2f}\n")
    print(f"{transaction_type.title()} completed. Invoice saved as {filename}")
