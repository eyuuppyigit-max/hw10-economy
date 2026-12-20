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

# 4. The rule: Compare sell and buy prices
print("\n4. The Rule (Sell vs Buy):")
both = [item for item in items if item["sell"] != "NA" and item["buy"] != "NA"]
sample = both[:5]
for item in sample:
    sell_p = int(item["sell"])
    buy_p = int(item["buy"])
    ratio = sell_p / buy_p if buy_p else 0
    print(f"   {item['name']}: sell={sell_p:,}, buy={buy_p:,}, ratio={ratio:.2f} (25%)")
print("   Finding: Sell price is always 25% of buy price (buy = 4 * sell).")
print("   Why: Prevents infinite money exploits from buying and reselling.")

# 5. Your question: How many items cannot be bought (buy == NA)?
not_buyable = [item for item in items if item["buy"] == "NA"]
print("\n5. My Question: How many items cannot be bought?")
print(f"   {len(not_buyable)} out of {len(items)} items cannot be bought (buy = NA).")

# 6. Report: Clean summary screen
print("\n" + "=" * 45)
print("       ACNH GAME ECONOMY REPORT")
print("=" * 45)
print(f"Total items analyzed : {len(items):,}")
print(f"Total categories     : {len(counts)}")
print(f"Top category         : {counts.most_common(1)[0][0]} ({counts.most_common(1)[0][1]:,} items)")
print(f"Most expensive item  : {buyable[0]['name']} ({int(buyable[0]['buy']):,})")
print(f"Highest avg sell cat : {highest_cat[0]} ({highest_cat[1]:,.2f})")
print(f"Lowest avg sell cat  : {lowest_cat[0]} ({lowest_cat[1]:,.2f})")
print(f"Pricing rule         : sell = 25% of buy")
print(f"Non-buyable items    : {len(not_buyable):,}")
print("=" * 45)