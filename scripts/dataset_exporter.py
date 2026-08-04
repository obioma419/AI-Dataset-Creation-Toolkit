import json
import csv

input_file = "datasets/sample_dataset/instruction_dataset.jsonl"
output_file = "outputs/instruction_dataset.csv"

with open(input_file, "r", encoding="utf-8") as infile:
    with open(output_file, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.writer(outfile)

        # Write the CSV header
        writer.writerow(["instruction", "response"])

        # Read each JSONL record and write it to the CSV
        for line in infile:
            item = json.loads(line)
            writer.writerow([
                item["instruction"],
                item["response"]
            ])

print("Dataset exported successfully!")
print(f"Saved to: {output_file}")