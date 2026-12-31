score = 78

# 1) if / elif / else
if score >= 85:
    print("ممتاز")
elif score >= 75:
    print("جيد جدًا")
elif score >= 65:
    print("جيد")
elif score >= 50:
    print("مقبول")
else:
    print("راسب")

# 2) شروط متداخلة
if score >= 50:
    if score >= 85:
        print("ممتاز")
    elif score >= 75:
        print("جيد جدًا")
    elif score >= 65:
        print("جيد")
    else:
        print("مقبول")
else:
    print("راسب")

# 3) قاموس بيربط الحد الأدنى بالتقدير
grades = {85: "ممتاز", 75: "جيد جدًا", 65: "جيد", 50: "مقبول"}
for low in sorted(grades, reverse=True):
    if score >= low:
        print(grades[low])
        break
else:
    print("راسب")

# 4) شرط مختصر متسلسل
print(
    "ممتاز" if score >= 85
    else "جيد جدًا" if score >= 75
    else "جيد" if score >= 65
    else "مقبول" if score >= 50
    else "راسب"
)
