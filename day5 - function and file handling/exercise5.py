def read_prices(filename="invoice.txt"):
    prices = []
    with open(filename, "r") as file:
        for line in file:
            if line.startswith("total ="):
                raw_value = int(line.split("=")[1])
                prices.append(raw_value)
    return prices

def get_total(prices: list, discount=0):
    print(f"Harga terbaca: {prices}")
    total = sum(prices)
    print(f"Discount: {discount}%")
    total = total - (total * discount / 100)
    return total

prices = read_prices("invoice.txt")
print(f"Total harga: {get_total(prices, 10)}")