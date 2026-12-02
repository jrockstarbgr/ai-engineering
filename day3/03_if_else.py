# ============================================
# Slide 13 - if-else Syntax
# ============================================

def send_application_form_by_email():
    print("(Formulir pendaftaran dikirim ke email...)")


user_age = int(input("Masukkan umur anda:"))

if user_age >= 17:
    # Jalan kalau kondisi TERPENUHI
    send_application_form_by_email()
    print("Check your email for the application form!")
else:
    # Jalan kalau kondisi TIDAK terpenuhi (else tidak punya kondisi)
    print("You are not eligible to sign-up!")

print("Have a nice day!")
