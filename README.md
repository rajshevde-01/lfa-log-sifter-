# LFA Log Sifter

## Overview
In security monitoring, the most frequent events are usually noise, while the rarest events are often the most significant. `lfa-log-sifter` is a Python-based CLI tool designed to perform Least Frequency Analysis on CSV or JSONL log files.

## Use Cases
- **Process Analysis**: Find the rarest process names running in your environment.
- **Network Triage**: Identify unique outbound connections to low-reputation or uncommon IPs.
- **User Auditing**: Spot rare sudo commands or unusual login locations.

## Usage
```bash
# Analyze the 'process_name' field in a CSV log
python3 lfa_sifter.py --file logs.csv --field process_name --limit 10

# Analyze a JSONL file for rare source IPs
python3 lfa_sifter.py --file connections.jsonl --field src_ip --jsonl
```