# For cyklus
for cislo in range (5):
    peint(f"číslo: {cislo}")
# Pole
ovoce = ["Jablko", "Hruška", "Pomeranč"]
print(ovoce)
print(ovoce[1])
# for cyklus a pole
for kus in ovoce:
    print(f"Mám rád: {kus}")
# N - tice
student = ("Anna", 17)
print(student[0])
print(student[1])

#For cyklus - Pole a n-tice
studenti = [("Anna", 17), ("Jan", 16), ("Eliška",18)]
for jmeno, vek in studenti:
    print(f"Jméno: {jmeno}, Věk: {vek}")