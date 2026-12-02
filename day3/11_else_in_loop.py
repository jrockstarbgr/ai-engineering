# ============================================
# Slide 35 - else pada Loop
# ============================================
# Password yang benar: python

attempt = 0

while attempt <= 3:
    password = input("Password: ")

    if password == "python":
        print("Authenticated!")
        break                  # keluar lewat break -> blok else di bawah DILEWATI
    else:
        print("Wrong password!")
        attempt += 1
else:
    # Dijalankan HANYA jika loop selesai normal (kondisi while jadi False), bukan karena break
    print("Maximum attempt reached! Account locked!")

# Demo yang disarankan:
# 1. Masukkan "python" langsung       -> Authenticated! (else tidak jalan)
# 2. Salah terus sampai kesempatan habis -> Account locked! (else jalan)
#
# CATATAN UNTUK DISKUSI (off-by-one):
# attempt mulai dari 0 dan kondisinya attempt <= 3, jadi user sebenarnya
# mendapat 4 kesempatan (0, 1, 2, 3). Kalau maksudnya 3 kali, ganti menjadi:
#     while attempt < 3:
