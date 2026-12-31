orders = [
    {"id": 101, "price": 300, "date": "2026-03-20"},
    {"id": 102, "price": 150, "date": "2026-03-18"},
    {"id": 103, "price": 300, "date": "2026-03-10"},
    {"id": 104, "price": 150, "date": "2026-03-25"},
]

cheapest = sorted(orders, key=lambda o: (o["price"], o["date"]))
for o in cheapest[:2]:
    print(o)
