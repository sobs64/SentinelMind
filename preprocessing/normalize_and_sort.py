# normalize_and_sort.py
import json
import os
from datetime import datetime

INPUT_FILE = r"C:\Users\swara\Desktop\SentinelMind\datalogs\all_logs.jsonl"
OUTPUT_FILE = r"C:\Users\swara\Desktop\SentinelMind\datalogs\all_logs_normalized_sorted.jsonl"

POSSIBLE_KEYS = ["TimeCreated", "Timestamp", "UtcTime", "EventTime", "time"]

def parse_time(val):
    if not val: return None
    # try ISO first
    try: return datetime.fromisoformat(val.replace("Z", "+00:00"))
    except: pass
    # try common winlog format: 08/07/2025 10:22:35
    for fmt in ("%m/%d/%Y %H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try: return datetime.strptime(val, fmt)
        except: continue
    return None

def normalize_record(record):
    # normalize timestamp
    norm_time = None
    for k in POSSIBLE_KEYS:
        if k in record:
            norm_time = parse_time(record[k])
            break
    record["normalized_time"] = norm_time.isoformat() if norm_time else None

    # unify fields
    record["event_type"] = record.get("EventID") or record.get("ProcessName") or record.get("TaskName") or "generic"
    return record

def normalize_and_sort(input_file, output_file):
    records = []
    with open(input_file, "r", encoding="utf-8") as infile:
        for line in infile:
            try:
                rec = json.loads(line.strip())
                records.append(normalize_record(rec))
            except: continue

    # sort by normalized time
    records.sort(key=lambda x: (x["normalized_time"] is None, x["normalized_time"]))

    with open(output_file, "w", encoding="utf-8") as out:
        for r in records:
            out.write(json.dumps(r) + "\n")

    print(f"✅ Normalized + Sorted {len(records)} logs → {output_file}")

if __name__ == "__main__":
    normalize_and_sort(INPUT_FILE, OUTPUT_FILE)
