def create_invoice(filename="invoice.txt"):
    with open(filename, "w") as file:
        while True:
            nama_buah = input("Masukkan nama buah (kosongkan untuk berhenti): ").strip()
            if nama_buah == "":
                break

            price = int(input("Masukkan harga satuan: "))
            qty = int(input("Masukkan jumlah (qty): "))
            total = price * qty

            file.write(f'nama buah = "{nama_buah}"\n')
            file.write(f"qty = {qty}\n")
            file.write(f"total = {total}\n")
            file.write(f"-\n")

    print(f'Invoice saved to "{filename}"\n')
    
    with open(filename, "r") as file:
        content = file.read()
        print(content)

create_invoice("invoice.txt")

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