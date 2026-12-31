items = [("كهربا", 450.0), ("نت", 320.5), ("مايه", 130.25)]

print(f"{'البند':<12}{'المبلغ':>10}")
total = 0.0
for name, amount in items:
    print(f"{name:<12}{amount:>10.2f}")
    total += amount
print(f"{'الإجمالي':<12}{total:>10,.2f}")
