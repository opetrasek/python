# Proměnné, spojení stringu a int

jmeno = "Petr"
vek = 18

# První varianta

print("Jméno: " + jmeno)
print("Věk: " + str(vek))

# Druhá varianta

print("Jméno: " + jmeno)
print("Věk: " , vek)

# Třetí varianta

print("Jméno: " + jmeno)
print(f"Věk: {vek}" )

# Varianta na jednom řádku

print(f"Jméno: {jmeno}, Věk: {vek}")

# Podmínky - if, elif, else

x = 10
if x > 5:
    print("x je větší než 5")
elif x == 5:
    print("x je rovno 5")
else:
    print("x je menší než 5")