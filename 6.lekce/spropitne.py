
ucet = float(input("Celková cena účtu v Kč: "))
sprop = int(input("Kolik dáš spropitného? (v procentech): "))
osoby = int(input("Mezi kolik lidí se účet dělí?: "))

spropitne = ucet * (sprop / 100)

celkem = ucet + spropitne

podil = celkem / osoby

print(f"Každý zaplatí: {podil:.2f} Kč")

while True:
    volba = input("Chcete pokračovat? ano/ne: ")
    if volba == "ano":
        break
    elif volba == "ne":
        exit()
    else:
        print("Zadejte správnou volbu")

