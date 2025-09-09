# save as merge_jsonl.py
import os
import json

# path to your datalogs folder
BASE_DIR = r"C:\Users\swara\Desktop\SentinelMind\datalogs"
OUTPUT_FILE = os.path.join(BASE_DIR, "all_logs.jsonl")

def merge_jsonl_files(base_dir, output_file):
    with open(output_file, "w", encoding="utf-8") as outfile:
        for root, _, files in os.walk(base_dir):
            for file in files:
                if file.lower().endswith(".jsonl") and file != os.path.basename(output_file):
                    file_path = os.path.join(root, file)
                    print(f"[+] Adding {file_path}")
                    with open(file_path, "r", encoding="utf-8") as infile:
                        for line in infile:
                            try:
                                data = json.loads(line.strip())
                                data["source_file"] = file  # add source tag
                                data["source_folder"] = os.path.basename(root)  # add folder tag
                                outfile.write(json.dumps(data) + "\n")
                            except json.JSONDecodeError:
                                continue
    print(f"\n✅ All JSONL files merged with source tags into: {output_file}")

if __name__ == "__main__":
    merge_jsonl_files(BASE_DIR, OUTPUT_FILE)
