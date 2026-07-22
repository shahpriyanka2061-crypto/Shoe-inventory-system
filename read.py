# ================= READ STOCK ==================
def read_stock(file_path="shoe.txt"):
    stock = {}
    try:
        with open(file_path, "r") as file:
            for line in file:
                if len(line.split()) == 0:  # skip empty line
                    continue
                parts = line.split(",")
                item_id = parts[0]
                stock[item_id] = [p.strip() for p in parts[1:]]
    except FileNotFoundError:
        print("Stock file not found.")
    return stock
