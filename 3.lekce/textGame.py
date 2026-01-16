print("Vítejte v mojí adventuře")
jmeno = input("Zadejte jméno")
print(f"Hráč: {jmeno}, vítej ve hře. ")
print("Nacházíš se v ponorce, kam se vyydáš?")
print("1) strojovna")
print("2) velitelství")
print("3) odpalovna torpéd")
volba = input("Zadejte jednu z možností: ")
if volba == "1":
    print("Začal hořet motor")
    print("Co uděláš?")
    print("1) Uhasím ho")
    print("2) Uteču co nejdál")
    volba = input("Zadejte jednu z možností: ")
    if volba == "1":
        print("Přežil jsi, motor byl uhašen")
    elif volba == "2":
        print("Požár zachvátil celou ponorku. Umřela celá posádka.")
elif volba == "2":
    print("Došel jsi ke kapitánovi")
    print("Co uděláš?")
    print("1) Poperu se s kapitánem")
    print("2) Vysunu periskop a podívám se po okolí")
    volba = input("Zadejte jednu z možností: ")
    if volba == "1":
        print("Souboj jsi vyhrál, teď jsi kapitánem ty!")
    elif volba == "2":
        print("Periskop spatřily okolní nepřátelské lodě. Tvoje ponorka se dostala pod těžkou palbu a byla potopena.")
elif volba == "3":
    print("Jedno z torpéd je poškozeno.")
    print("Co uděláš?")
    print("1) Odpálím ho z ponorky.")
    print("2) Nahlásím to veliteli.")
    volba = input("Zadejte jednu z možností: ")
    if volba == "1":
        print("Torpédo vybuchlo při odpalu, ponorka se potopila.")
    elif volba == "2":
        print("Velitel připlul k pobřeží a torpédo bylo bezpečně zneškodněno, přežil jsi.")
print("Pro ukončení stiskni ENTER!")

