chatbot_users = {"U001", "U002", "U003", "U004", "U005"}
image_gen_users = {"U003", "U005", "U006", "U007"}

kedua_fitur = chatbot_users.intersection(image_gen_users)

hanya_chatbot = chatbot_users.difference(image_gen_users)

semua_user = chatbot_users.union(image_gen_users)

print("Pakai kedua fitur:", kedua_fitur)
print("Hanya pakai Chatbot:", hanya_chatbot)
print("Total semua user aktif:", len(semua_user))
