print ("Vítejte v mém testu")
otazky = [
    ("Kolik je 1+1?", "2")
    ("Kdo je prezidentem ČR?", "Petr Pavel")
]
body = 0
for otazka, spravna in otazky:
    odpoved = input("f{otazka} Zadej správnou odpověď")
    if odpoved == spravna:
        print("Správně")
        body = 1
    else:
        print("Špatně")
input(f"ZískaL jsi {body} bodů/y")



