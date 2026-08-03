import json

file_path = "datasets/processed/cleaned_dataset.jsonl"

instructions = []

with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        instructions.append(item["instruction"])

lengths = [len(i) for i in instructions]

print("=" * 50)
print("Dataset Statistics")
print("=" * 50)

print(f"Total records: {len(instructions)}")
print(f"Average instruction length: {sum(lengths)/len(lengths):.2f} characters")
print(f"Longest instruction: {max(lengths)} characters")
print(f"Shortest instruction: {min(lengths)} characters")