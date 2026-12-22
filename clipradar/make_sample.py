#!/usr/bin/env python3
"""Write SYNTHETIC videos to sample.csv so the tool can be tried without real data."""
import csv
import random
from datetime import date, timedelta

random.seed(7)
PRODUCTS = [("Demo Curl Ribbon", "Beauty", 14), ("Demo Desk Vacuum", "Home", 19),
            ("Demo Posture Strap", "Health", 22), ("Demo Pan Set", "Kitchen", 39)]
HOOKS = ["Have you tried this yet?", "Stop scrolling if your desk is a mess.", "Tired of frizzy hair?",
         "This is $9 off today.", "Everyone is obsessed with this.", "POV I finally fixed my mornings."]

rows = []
for i in range(120):
    product, category, price = random.choice(PRODUCTS)
    views = int(random.lognormvariate(10.5, 1.2))
    ai = random.random() < .3
    units = int(views * random.uniform(0, .006))
    level, daily = units * price / 10 + 20, []
    for day in range(14):
        level = max(level * random.uniform(.7, 1.4), 5)
        daily.append(f"{date(2026, 12, 8) + timedelta(days=day)}:{level:.2f}")
    rows.append({
        "gmv_history": ";".join(daily), "commission_rate": random.choice([8, 10, 15, 20]),
        "saves": int(views * random.uniform(0, .004)),
        "video_id": f"sample-{i:03}", "creator": f"@sample_creator_{random.randint(1, 25)}",
        "product": product, "category": category, "price": price,
        "caption": f"{product} #ad #tiktokshop" + (" #aiugc" if ai and i % 2 else ""),
        "transcript": random.choice(HOOKS) + " Tap the orange cart.",
        "posted": date(2026, 12, 1) + timedelta(days=random.randint(0, 20)),
        "duration": random.randint(8, 75), "views": views,
        "likes": int(views * random.uniform(.02, .12)), "comments": int(views * random.uniform(0, .01)),
        "shares": int(views * random.uniform(0, .02)), "units_sold": units,
        "ai_label": "true" if ai and not i % 2 else "",
    })
with open("sample.csv", "w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, rows[0])
    writer.writeheader()
    writer.writerows(rows)
print("wrote sample.csv (synthetic)")
