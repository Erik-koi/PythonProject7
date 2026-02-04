names = []

while True:
    name = input()
    if name == "":
        break
    if name in names:
        print("Aiemmin syötetty nimi")
    else:
        print("Uusi nimi")
        names.append(name)
    for n in names:
        print(n)