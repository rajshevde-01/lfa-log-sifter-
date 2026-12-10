#!/usr/bin/env python3
import csv
import json
import argparse
import sys
from collections import Counter

def analyze_lfa(file_path, field, limit=20, is_jsonl=False):
    counts = Counter()
    total = 0

    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            if is_jsonl:
                for line in f:
                    if not line.strip(): continue
                    data = json.loads(line)
                    val = data.get(field)
                    if val is not None:
                        counts[str(val)] += 1
                        total += 1
            else:
                reader = csv.DictReader(f)
                for row in reader:
                    val = row.get(field)
                    if val is not None:
                        counts[str(val)] += 1
                        total += 1

        if not counts:
            print(f"[!] No data found for field: {field}")
            return

        # Sort by frequency ascending
        sorted_counts = sorted(counts.items(), key=lambda x: x[1])
        
        print(f"\n[+] LFA Report for: {field}")
        print(f"[+] Total Records: {total}")
        print(f"[+] Unique Values: {len(counts)}")
        print("-" * 60)
        print(f"{'Value':<45} | {'Count':<7} | {'%':<5}")
        print("-" * 60)

        for val, count in sorted_counts[:limit]:
            percentage = (count / total) * 100
            print(f"{val[:45]:<45} | {count:<7} | {percentage:.2f}%")

    except FileNotFoundError:
        print(f"[!] Error: File {file_path} not found.")
    except Exception as e:
        print(f"[!] Unexpected error: {e}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Least Frequency Analysis Log Sifter')
    parser.add_argument('--file', required=True, help='Path to log file (CSV or JSONL)')
    parser.add_argument('--field', required=True, help='Field/Column name to analyze')
    parser.add_argument('--limit', type=int, default=15, help='Number of rare results to show')
    parser.add_argument('--jsonl', action='store_true', help='Set if input is JSONL format')
    
    args = parser.parse_args()
    analyze_lfa(args.file, args.field, args.limit, args.jsonl)