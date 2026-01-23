def get_commentary(stock_symbol):
    file_path = f"assets/{stock_symbol.upper()}.txt"

    with open(file_path, "r") as file:
        text = file.read()

    return text
