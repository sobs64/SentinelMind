# save as sort_jsonl_by_time.py
import json
import os
from datetime import datetime

INPUT_FILE = r"C:\Users\swara\Desktop\SentinelMind\datalogs\all_logs.jsonl"
OUTPUT_FILE = r"C:\Users\swara\Desktop\SentinelMind\datalogs\all_logs_sorted.jsonl"

# common timestamp fields across artifacts
POSSIBLE_KEYS = ["TimeCreated", "Timestamp", "UtcTime", "EventTime", "time"]

def extract_time(record):
    for key in POSSIBLE_KEYS:
        if key in record:
            try:
                return datetime.fromisoformat(record[key].replace("Z", "+00:00"))
            except Exception:
                pass
    return None  # if no valid timestamp found

def sort_jsonl(input_file, output_file):
    records = []
    with open(input_file, "r", encoding="utf-8") as infile:
        for line in infile:
            try:
                record = json.loads(line.strip())
                record["_parsed_time"] = extract_time(record)
                records.append(record)
            except json.JSONDecodeError:
                continue

    # sort by parsed time, fallback = None goes last
    records.sort(key=lambda x: (x["_parsed_time"] is None, x["_parsed_time"]))

    with open(output_file, "w", encoding="utf-8") as outfile:
        for r in records:
            r.pop("_parsed_time", None)  # remove helper field
            outfile.write(json.dumps(r) + "\n")

    print(f"✅ Sorted {len(records)} records by timestamp → {output_file}")

if __name__ == "__main__":
    sort_jsonl(INPUT_FILE, OUTPUT_FILE)
