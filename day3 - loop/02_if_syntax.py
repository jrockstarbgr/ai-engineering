# ============================================
# Slide 11-12 - if Syntax & Indentation
# ============================================

# Fungsi contoh (di slide hanya ilustrasi), supaya kode bisa dijalankan
def send_application_form_by_email():
    print("(Formulir pendaftaran dikirim ke email...)")

user_age = int(input("Masukkan umur anda:"))
if user_age >= 17:
    # Blok ini HANYA jalan kalau umur >= 17 (perhatikan indentasi)
    send_application_form_by_email()
    print("Check your email for the application form!")

# Baris ini TIDAK menjorok, jadi SELALU dijalankan
print("Have a nice day!")

# Demo yang disarankan:
# 1. Jalankan dengan input 20 -> semua pesan muncul
# 2. Jalankan dengan input 15 -> hanya "Have a nice day!"
# 3. Coba hapus indentasi baris print(...) di dalam if -> lihat hasilnya / error
