from pathlib import Path
from zipfile import ZipFile

with ZipFile("report-k0tv13nc.zip") as archive:
    Path("report.md").write_bytes(archive.read("report.md"))

print("Extracted report.md")

##size based chunking
print("Characters in each section chunk:")
print([len(chunk) for chunk in chunks])

print("\nFirst size-based chunk (150 characters):")
print(report[:150])

***OUTPUT***

Characters in each section chunk:
[69, 1962, 856, 1137, 1180, 1245, 1172, 1183, 1225, 1144, 1232, 1175, 1159, 1350, 2187]

First size-based chunk (150 characters):
# **Annual Interdisciplinary Research Review: Cross-Domain Insights**

##Executive Summary

This report synthesizes the key findings and ongoing rese

##structured based chunking
import re
from pathlib import Path


def chunk_by_section(text):
    sections = re.split(r"(?m)(?=^## )", text)
    return [section.strip() for section in sections if section.strip()]


report = Path("report.md").read_text(encoding="utf-8-sig")
chunks = chunk_by_section(report)

print(f"Created {len(chunks)} chunks.")

for number, chunk in enumerate(chunks, start=1):
    print(number, chunk.splitlines()[0])


***OUTPUT***

Created 15 chunks.
1 # **Annual Interdisciplinary Research Review: Cross-Domain Insights**
2 ## Executive Summary
3 ## Table of Contents
4 ## Methodology
5 ## Section 1: Medical Research - Understanding XDR-471 Syndrome
6 ## Section 2: Software Engineering - Project Phoenix Stability Enhancements
7 ## Section 3: Financial Analysis - Q3 Performance and Outlook
8 ## Section 4: Scientific Experimentation - Characterization of Material Composite XT-5
9 ## Section 5: Legal Developments - Navigating IP Precedents and Regulatory Shifts
10 ## Section 6: Product Engineering - Finalizing Model Zircon-5 Specifications
11 ## Section 7: Historical Research - Re-evaluating the Galveston Accords (1921)
12 ## Section 8: Project Management - Progress on Project Cerberus Phase 2B
13 ## Section 9: Pharmaceutical Development - Compound CTX-204b Phase IIa Update
14 ## Section 10: Cybersecurity Analysis - Incident Response Report: INC-2023-Q4-011
15 ## Future Directions
