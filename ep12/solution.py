sales = (
    ("keyboard", 3, 250),
    ("mouse", 5, 120),
    ("monitor", 2, 1800),
    ("mouse", 1, 120),
)

totals = {}
for name, qty, price in sales:
    totals[name] = totals.get(name, 0) + qty * price

first, *rest = sales
last = rest[-1]

print(totals)
print(first, last, len(rest))
