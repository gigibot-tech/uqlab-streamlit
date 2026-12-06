import argparse
import os
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

parser = argparse.ArgumentParser(description="Categorize markdown files in a directory.")
parser.add_argument(
    "--directory",
    "-d",
    default=str(PROJECT_ROOT),
    help="Directory to scan (default: project root).",
)
args = parser.parse_args()

# Get all .md files
md_files = [f for f in os.listdir(args.directory) if f.endswith('.md')]

# Define categories based on keywords
categories = {
    'Architecture & Design': ['ARCHITECTURE', 'DESIGN', 'SCHEMA', 'FLOW', 'STRUCTURE'],
    'Fixes & Debugging': ['FIX', 'DEBUG', 'ERROR', 'ISSUE', 'TROUBLESHOOT'],
    'UI & Frontend': ['UI', 'STREAMLIT', 'PROGRESSIVE', 'VISUALIZATION', 'CHART'],
    'Backend & API': ['BACKEND', 'API', 'STARTUP'],
    'Refactoring & Cleanup': ['REFACTOR', 'CLEANUP', 'REORGANIZATION', 'CONSOLIDATION'],
    'Configuration': ['CONFIG', 'SETUP'],
    'Documentation & Guides': ['README', 'GUIDE', 'QUICKSTART', 'DOCUMENTATION'],
    'Testing & Validation': ['TEST', 'VALIDATION', 'VERIFICATION'],
    'Features & Implementation': ['IMPLEMENTATION', 'FEATURE', 'ENHANCEMENT'],
    'Analysis & Planning': ['ANALYSIS', 'PLAN', 'INVENTORY', 'MAP'],
}

# Categorize files
categorized = defaultdict(list)
uncategorized = []

for file in sorted(md_files):
    file_upper = file.upper()
    matched = False
    
    for category, keywords in categories.items():
        if any(keyword in file_upper for keyword in keywords):
            categorized[category].append(file)
            matched = True
            break
    
    if not matched:
        uncategorized.append(file)

# Print results
print(f"Total .md files: {len(md_files)}\n")
print("=" * 80)

for category in sorted(categories.keys()):
    files = categorized[category]
    if files:
        print(f"\n{category} ({len(files)} files):")
        print("-" * 80)
        for f in files:
            print(f"  • {f}")

if uncategorized:
    print(f"\nUncategorized ({len(uncategorized)} files):")
    print("-" * 80)
    for f in uncategorized:
        print(f"  • {f}")

print("\n" + "=" * 80)
print(f"\nSummary:")
for category in sorted(categories.keys()):
    count = len(categorized[category])
    if count > 0:
        print(f"  {category}: {count}")
if uncategorized:
    print(f"  Uncategorized: {len(uncategorized)}")
