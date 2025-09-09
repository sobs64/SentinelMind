# save as csv_to_json.py inside preprocessing/
import csv
import json
import os

# path to your datalogs folder
BASE_DIR = r"C:\Users\swara\Desktop\SentinelMind\datalogs"

def csv_to_jsonl(csv_file, jsonl_file):
    with open(csv_file, "r", encoding="utf-8", errors="ignore") as f:
        reader = csv.DictReader(f)
        with open(jsonl_file, "w", encoding="utf-8") as out:
            for row in reader:
                out.write(json.dumps(row) + "\n")

def process_all_csv(base_dir):
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.lower().endswith(".csv"):
                csv_path = os.path.join(root, file)
                jsonl_path = os.path.splitext(csv_path)[0] + ".jsonl"
                try:
                    csv_to_jsonl(csv_path, jsonl_path)
                    print(f"[OK] {csv_path} → {jsonl_path}")
                except Exception as e:
                    print(f"[ERROR] {csv_path}: {e}")

if __name__ == "__main__":
    process_all_csv(BASE_DIR)
