# ============================================
# Slide 22-24 - range() dan Iterable
# ============================================

print("=== range() ===")
# range(stop) / range(start, stop) / range(start, stop, step)
# Catatan: angka stop TIDAK ikut.
print("range(10)       ->", list(range(10)))         # 0..9
print("range(1, 10)    ->", list(range(1, 10)))      # 1..9
print("range(1, 10, 2) ->", list(range(1, 10, 2)))   # 1, 3, 5, 7, 9

# Kuis cepat untuk siswa:
print("range(2, 11, 3) ->", list(range(2, 11, 3)))   # 2, 5, 8
print("range(5, 0, -1) ->", list(range(5, 0, -1)))   # 5, 4, 3, 2, 1 (step boleh negatif)

print()
print("=== Contoh Iterable ===")
contoh_iterable = {
    "String":     "Python",
    "List":       ["Apple", "Banana", "Orange"],
    "Tuple":      (10, 20, 30),
    "Dictionary": {"name": "John", "age": 20},
    "Set":        {1, 2, 3},
    "Range":      range(5),
}

for nama_tipe, isi in contoh_iterable.items():
    print(f"{nama_tipe}: dijelajahi satu per satu ->", end=" ")
    for elemen in isi:
        print(elemen, end=" ")
    print()
