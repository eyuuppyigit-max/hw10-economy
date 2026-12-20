import csv
from collections import Counter

with open("acnh_items.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    items = list(reader)

# 1. Categories: Top 5 categories by item count
counts = Counter(item["category"] for item in items)
print("1. Top 5 Categories:")
for category, count in counts.most_common(5):
    print(f"   {category}: {count}")