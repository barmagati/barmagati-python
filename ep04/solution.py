name = "برمجاتي"
birth_year = 2005
price = 249.99
is_student = True

print(name, type(name))
print(birth_year, type(birth_year))
print(price, type(price))
print(is_student, type(is_student))

year_text = str(birth_year)
print(year_text, type(year_text))

try:
    print(year_text + 1)
except TypeError as e:
    print("TypeError:", e)
