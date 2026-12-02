# ============================================
# Slide 17 - Python Nested if
# ============================================

# Fungsi contoh (di slide hanya ilustrasi). Di sini kita buat versi sederhana:
# NIK dianggap valid jika terdiri dari 16 digit angka.
def validate_NIK(nik):
    return len(nik) == 16 and nik.isdigit()


def send_application_form_by_email():
    print("(Formulir pendaftaran dikirim ke email...)")


user_age = int(input("Masukkan umur anda:"))

if user_age >= 17:
    nik = input("Masukkan NIK anda:")
    is_nik_valid = validate_NIK(nik)
    if is_nik_valid:                     # nested if: hanya dicek kalau umur >= 17
        send_application_form_by_email()
        print("Check your email for the application form!")
    else:
        print("NIK is not valid!")
elif user_age == 16:
    print("You need your parents permission to sign-up!")
else:
    print("You are not eligible to sign-up!")

print("Have a nice day!")

# Demo 3 skenario:
# 1. Umur 20, NIK 1234567890123456  -> formulir terkirim
# 2. Umur 20, NIK 123               -> "NIK is not valid!"
# 3. Umur 16                        -> NIK tidak pernah ditanyakan
