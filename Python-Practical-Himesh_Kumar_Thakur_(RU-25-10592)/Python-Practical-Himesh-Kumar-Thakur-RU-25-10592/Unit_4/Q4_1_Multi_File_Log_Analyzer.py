# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
log_file = BASE / "server.log"
report_file = BASE / "report.txt"
audit_file = BASE / "audit.txt"

sample_logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:02:00 INFO User login successful",
    "2026-12-19 09:04:00 WARNING High memory usage detected",
    "2026-12-19 09:05:00 INFO Request processed",
    "2026-12-19 09:07:00 ERROR Database connection failed",
    "2026-12-19 09:08:00 INFO Retrying database connection",
    "2026-12-19 09:10:00 INFO Database connection restored",
    "2026-12-19 09:12:00 WARNING CPU usage above threshold",
    "2026-12-19 09:15:00 INFO User logout successful",
    "2026-12-19 09:17:00 ERROR File not found",
    "2026-12-19 09:20:00 INFO Backup process started",
    "2026-12-19 09:22:00 INFO Backup process completed",
    "2026-12-19 09:25:00 WARNING Disk space running low",
    "2026-12-19 09:27:00 INFO Health check passed",
    "2026-12-19 09:30:00 ERROR Authentication service unavailable",
    "2026-12-19 09:32:00 INFO Service restart initiated",
    "2026-12-19 09:34:00 INFO Service restart completed",
    "2026-12-19 09:36:00 WARNING Unusual traffic detected",
    "2026-12-19 09:38:00 INFO Monitoring active",
    "2026-12-19 09:40:00 ERROR Network timeout occurred"
]

with open(log_file, "w", encoding="utf-8") as file:
    file.write("\\n".join(sample_logs) + "\\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
words = Counter()
characters = sum(len(line) for line in lines)
for line in lines:
    parts = line.split()
    for level in ("INFO", "WARNING", "ERROR"):
        if level in parts:
            severity[level] += 1
    words.update(word.strip(".,:;!?").lower() for word in parts)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {sum(words.values())}",
    f"Total characters: {characters}",
    "",
    "Severity counts:"
]
for level in ("INFO", "WARNING", "ERROR"):
    report.append(f"{level}: {severity[level]}")
report += ["", "Top 5 frequent words:"]
report += [f"{word}: {count}" for word, count in words.most_common(5)]

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\\n".join(report) + "\\n")

with open(audit_file, "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\\n")

print("\\n".join(report))
print(f"\\nFiles saved in: {BASE}")
