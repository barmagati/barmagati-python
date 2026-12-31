raw = ["  Ahmed ", "SARA", "   ", " mona  ", "KhAlEd", ""]

clean = [n.strip().lower() for n in raw if n.strip()]

print(len(clean))
for name in clean:
    print(name)
