TAX = 0.14

name = input("اسم البند: ")
price_raw = input("السعر: ")
qty_raw = input("الكمية: ")

try:
    price = float(price_raw)
    qty = int(qty_raw)
except ValueError:
    print("السعر لازم يكون رقم، والكمية عدد صحيح. حاول تاني.")
else:
    subtotal = price * qty
    tax = subtotal * TAX
    total = subtotal + tax
    print(f"البند: {name}")
    print(f"السعر: {price:.2f}")
    print(f"الكمية: {qty}")
    print(f"الإجمالي قبل الضريبة: {subtotal:.2f}")
    print(f"الضريبة 14%: {tax:.2f}")
    print(f"الإجمالي النهائي: {total:.2f}")
