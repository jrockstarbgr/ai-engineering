# ============================================
# Slide 4 - Review: Boolean, Comparison, Logical
# ============================================

x = 5

print("=== Operator Perbandingan (x = 5) ===")
print("x == 8   ->", x == 8)    # False
print("x == 5   ->", x == 5)    # True
print("x != 8   ->", x != 8)    # True
print("x > 8    ->", x > 8)     # False
print("x < 8    ->", x < 8)     # True
print("x >= 8   ->", x >= 8)    # False
print("x <= 8   ->", x <= 8)    # True
print('x == "5" ->', x == "5")  # False

print()
print("=== Operator Logika (x = 5) ===")
print("x > 3 and x < 10 ->", x > 3 and x < 10)   # True (keduanya benar)
print("x < 3 or x == 5  ->", x < 3 or x == 5)    # True (salah satu benar)
print("not (x > 5)      ->", not (x > 5))        # True (dibalik)

# Tantangan untuk siswa: apa hasil ini?
print("not (x > 3 and x < 10) ->", not (x > 3 and x < 10))  # False
