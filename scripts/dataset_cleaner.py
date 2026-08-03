import json

input_file = "datasets/sample_dataset/instruction_dataset.jsonl"
output_file = "datasets/processed/cleaned_dataset.jsonl"

seen = set()
cleaned = []

with open(input_file, "r", encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)

        instruction = item.get("instruction", "").strip()

        if not instruction:
            continue

        if instruction in seen:
            continue

        seen.add(instruction)
        cleaned.append(item)

with open(output_file, "w", encoding="utf-8") as f:
    for item in cleaned:
        f.write(json.dumps(item) + "\n")

print(f"Cleaning complete!")
print(f"Saved {len(cleaned)} records.")