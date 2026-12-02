# ============================================
# Slide 33-34 - break dan continue
# ============================================

print("=== break (slide 33) ===")
money = 10
chocolate_stock = 5

while money > 0:
    print("Buying $1 Chocolate...")
    if chocolate_stock == 0:
        print("Chocolate out of stock!")
        break                  # keluar dari loop SEKARANG JUGA
    money = money - 1
    chocolate_stock = chocolate_stock - 1

print("Sisa uang:", money)     # masih 5, loop berhenti karena break

print()
print("=== continue (slide 34) ===")
money = 10
day = 1

while money > 0:
    print(f"Hari ke-{day}: Buying $1 Chocolate...")
    if day == 7:
        print("Free chocolate today!")
        day = day + 1          # WAJIB naikkan day dulu, kalau tidak -> infinite loop
        continue               # lewati 2 baris di bawah, lanjut ke putaran berikutnya
    money = money - 1
    day = day + 1

print("Selesai. Sisa uang:", money, "| hari terakhir:", day)

# Diskusi dengan siswa:
# - Apa bedanya break dan continue?
# - Coba hapus baris "day = day + 1" di dalam if. Apa yang terjadi?
