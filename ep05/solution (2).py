name = "report.final.pdf"
code = "EG-CAI-2026"
email = "barmagati.dev@gmail.com"

print(name.split(".")[-1])          # pdf
print(name.rsplit(".", 1)[0])       # report.final
print(name[:3])                     # rep
print(name[::-1])                   # fdp.lanif.troper
print(code[3:6])                    # CAI
print(email[:email.index("@")])     # barmagati.dev
