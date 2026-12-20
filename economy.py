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

# 2. Most expensive: Top 5 items with highest buy price (skip NA)
buyable = [item for item in items if item["buy"] != "NA"]
buyable.sort(key=lambda x: int(x["buy"]), reverse=True)
print("\n2. Top 5 Most Expensive (by buy price):")
for item in buyable[:5]:
    price = int(item["buy"])
    print(f"   {item['name']}: {price:,}")

# 3. Average sell per category (highest and lowest)
from collections import defaultdict

sell_by_cat = defaultdict(list)
for item in items:
    if item["sell"] != "NA":
        sell_by_cat[item["category"]].append(int(item["sell"]))

avg_sells = {cat: sum(vals) / len(vals) for cat, vals in sell_by_cat.items()}
highest_cat = max(avg_sells.items(), key=lambda x: x[1])
lowest_cat = min(avg_sells.items(), key=lambda x: x[1])

print("\n3. Average Sell Price per Category:")
print(f"   Highest: {highest_cat[0]} ({highest_cat[1]:,.2f})")
print(f"   Lowest:  {lowest_cat[0]} ({lowest_cat[1]:,.2f})")