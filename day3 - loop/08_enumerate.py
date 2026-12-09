# ============================================
# Slide 27-29 - enumerate()
# ============================================

print("=== Pasangan (index, elemen) - slide 28 ===")
print("enumerate(range(5)) ->", list(enumerate(range(5))))
print('enumerate("halo")   ->', list(enumerate("halo")))
print('enumerate(["a","b"]) ->', list(enumerate(["a", "b"])))

print()
print("=== for dengan enumerate - slide 29 ===")
kata = "hai"

for indeks, huruf in enumerate(kata):
    print(f"Huruf ke-{indeks} dari '{kata}' adalah {huruf}")

print()
print("=== Bonus: penomoran mulai dari 1 (parameter start) ===")
for indeks, huruf in enumerate(kata, start=1):
    print(f"Huruf ke-{indeks} dari '{kata}' adalah {huruf}")
