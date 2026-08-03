import json

filename = "datasets/sample_dataset/instruction_dataset.jsonl"

valid = 0
invalid = 0

with open(filename, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        try:
            data = json.loads(line)

            if "instruction" in data and "response" in data:
                valid += 1
            else:
                invalid += 1
                print(f"Line {line_number}: Missing required fields.")

        except json.JSONDecodeError:
            invalid += 1
            print(f"Line {line_number}: Invalid JSON.")

print("\nValidation Complete")
print(f"Valid entries: {valid}")
print(f"Invalid entries: {invalid}")