# ============================================
# Slide 14 - if-elif-else Syntax
# ============================================

def send_application_form_by_email():
    print("(Formulir pendaftaran dikirim ke email...)")


user_age = int(input("Masukkan umur anda:"))

if user_age >= 17:                       # kondisi pertama
    send_application_form_by_email()
    print("Check your email for the application form!")
elif user_age == 16:                     # dicek HANYA jika kondisi pertama False
    print("You need your parents permission to sign-up!")
else:                                    # sisanya (di bawah 16)
    print("You are not eligible to sign-up!")

print("Have a nice day!")

# Demo yang disarankan: coba input 20, 16, dan 10.
# Hanya SATU blok yang jalan setiap kali program dijalankan.
