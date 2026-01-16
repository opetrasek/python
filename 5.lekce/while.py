i = 1
while i<= 5:
    print(i)
    i += 1
#Opakované výpisy
pocet = 1
while pocet <= 10:
    print("Ahoj")
    pocet += 1 
    #Odpočítávání 10 - 1 a Start
cislo = 10
while cislo >= 1:
    print(f"Odpočet: {cislo}")
    cislo -= 1
if cislo == 0:
    print("Start")

#heslo
heslo = input("Zadejte heslo:")
while heslo != "Dvorak":
    print("Špatně")
    heslo = input ("Zadejte heslo: ")
print("Gratuluju")

#menu aplikace
print("Vítejte v aplikaci")
print("Menu")
print("1)Start hry")
print("2) Konec")
while True:
    volba = input("Zadejte jednu z možností")
    if volba == "1":
        while True:
        print("lokace hry 1")
        volba = input()
        if volba == "1":
            exit()

    elif volba == "2":
        exit()
