# Day 1 - Learning Regex (Log Analyzer)

import re

text = """
2026-01-01 10:00 | INFO | user=A12 | action=login | status=success
2026-01-01 10:05 | ERROR | user=B7 | action=login | status=fail
2026-01-01 10:10 | INFO | user=C345 | action=upload | status=success
2026-01-01 10:15 | INFO | user=D90 | action=download | status=success
2026-01-01 10:20 | ERROR | user=E1 | action=login | status=fail
2026-01-01 10:25 | INFO | user=F678 | action=upload | status=success
"""

pattern = r"(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2})\s\|\sINFO\s\|\suser=([A-Z]\d{2,})\s\|\saction=(\w+)\s\|\sstatus=success"

for match in re.finditer(pattern, text):
    print(match.group(1), "|", match.group(2), "|", match.group(3))