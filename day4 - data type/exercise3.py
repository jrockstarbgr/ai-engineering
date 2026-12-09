experiments = {
    "EXP-01": {"model": "Random Forest", "params": (100, 10), "accuracy": 0.82},
    "EXP-02": {"model": "XGBoost", "params": (200, 6), "accuracy": 0.89},
    "EXP-03": {"model": "LightGBM", "params": (150, 8), "accuracy": 0.87}
}

experiments["EXP-04"] = {
    "model": "CatBoost",
    "params": (300, 7),
    "accuracy": 0.91
}

exp_05 = experiments.get("EXP-05", False)
if exp_05:
    print("Cek EXP-05:", exp_05.get("accuracy"))
else:
    print("Cek EXP-05: Eksperimen tidak ditemukan")

best_id = ""
best_acc = 0.0

for key, val in experiments.items():
    model = val["model"]
    acc = val["accuracy"]
    
    print(f"{key} - {model}: {acc}")
    
    if acc > best_acc:
        best_acc = acc
        best_id = key

print(f"Model terbaik: {best_id} ({best_acc})")
                                                                                                                                                                                                                                                                        