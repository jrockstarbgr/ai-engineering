# ============================================
# Slide 31-32 - while Syntax
# ============================================

print("=== while dengan count (slide 31) ===")
count = 1                      # 1. nilai awal

while count <= 3:              # 2. kondisi
    print(count)
    count += 1                 # 3. perubahan nilai (sama dengan count = count + 1)

print("Loop selesai, count =", count)   # count = 4

print()
print("=== while dengan money (slide 32) ===")
money = 10                     # initial condition

while money > 0:               # evaluasi money
    print("Buying $1 Chocolate...")
    money = money - 1          # kurangi money agar loop bisa berhenti

print("Uang habis, loop berhenti. money =", money)

# DEMO INFINITE LOOP (hati-hati!):
# Hapus tanda # di bawah ini lalu jalankan.
# Tekan Ctrl + C untuk menghentikan program.
#
# money = 10
# while money > 0:
#     print("Buying $1 Chocolate...")
#     # lupa mengurangi money -> loop tidak pernah berhenti
