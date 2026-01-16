otazky = [
    ("1.otazka", "Spravna odpoved")
    ("2.otazka", "Odpoved")
]
body = 0
for otazka, spravna in otazky:
    odpoved = input("f{otazka} Zadej správnou odpověď")
    if odpoved == spravna:
        print("Správně")
        body += 1
    else:
        print("Špatně")
input(f"ZískaL jsi {body} bodů/y")