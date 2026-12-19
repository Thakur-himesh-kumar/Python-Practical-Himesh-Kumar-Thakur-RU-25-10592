# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent
csv_path = BASE / "students.csv"
json_path = BASE / "students_cleaned.json"
xml_path = BASE / "students_cleaned.xml"
html_path = BASE / "students_report.html"

sample = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Pass"],
    [2, "Riya", "Cybersecurity", 92, "Pass"],
    [3, "Kabir", "CSE", 76, "Pass"],
    [4, "Neha", "IT", 67, "Pass"],
    [5, "Ishaan", "Cybersecurity", 54, "Pass"],
    [6, "Meera", "IT", 81, "Pass"],
    [7, "Arjun", "CSE", 39, "Fail"],
    [8, "Sara", "Cybersecurity", 95, "Pass"],
    [9, "Dev", "IT", 73, "Pass"],
    [10, "Anaya", "CSE", 84, "Pass"],
    [11, "Rahul", "IT", 48, "Fail"],
    [12, "Pooja", "Cybersecurity", 79, "Pass"]
]
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(sample)

with open(csv_path, newline="", encoding="utf-8") as f:
    records = list(csv.DictReader(f))
for row in records:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = 50
cleaned = [row for row in records if row["Score"] >= threshold]
scores = [row["Score"] for row in records]
groups = {}
for row in records:
    groups.setdefault(row["Branch"], []).append(row["Score"])

summary = {
    "record_count": len(records),
    "threshold": threshold,
    "mean_score": round(mean(scores), 2),
    "minimum_score": min(scores),
    "maximum_score": max(scores),
    "branch_statistics": {
        branch: {"count": len(values), "mean": round(mean(values), 2),
                 "min": min(values), "max": max(values)}
        for branch, values in groups.items()
    },
    "filtered_records": cleaned
}
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_path, encoding="utf-8", xml_declaration=True)

headers = ["ID", "Name", "Branch", "Score", "Status"]
html_rows = "".join("<tr>" + "".join(f"<td>{row[h]}</td>" for h in headers) + "</tr>" for row in cleaned)
html = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #bbb;padding:9px;text-align:left}th{background:#203b60;color:white}
tr:nth-child(even){background:#eef3f8}</style></head><body>
<h1>Cleaned Student Report</h1>
<p>Records: """ + str(len(cleaned)) + f""" | Score threshold: {threshold}</p>
<table><tr>""" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>" + html_rows + "</table></body></html>"
html_path.write_text(html, encoding="utf-8")

print("CSV read successfully.")
print("Total records:", len(records))
print("Mean / Min / Max:", round(mean(scores), 2), min(scores), max(scores))
print("Branch statistics:", summary["branch_statistics"])
print("Records meeting threshold:", len(cleaned))
print("Created:", json_path.name, xml_path.name, html_path.name)
