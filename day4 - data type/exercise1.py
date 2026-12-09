raw_tokens = ["ai", "python", "data", "AI", "model", "python", "Data", "llm", "ai", "training"]

lower = [kata.lower() for kata in raw_tokens]

vocabulary = sorted(set(lower))

print(f"Vocabulary: {vocabulary}")
print(f"Total kata unik: {len(vocabulary)}")