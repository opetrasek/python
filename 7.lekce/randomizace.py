import = random

hodkostky = random.randint(1,6)
print(f"Hod kostky: {hodkostky}")

#seznamy a randomizace
ovoce = ["Jablko", "Hruška", "Banán"]
ovoce[1] = "Nektarinka"
ovoce.append("Meruňka")
print(ovoce[-1])
print(ovoce[0])
print(ovoce[1])
print(random.choice(ovoce))

#výběr plátce
lidi = ["Jáchym", "Pepa", "Matouš"]
print(lidi[-1])
print(lidi[0])
print(lidi[1])
print(f"Za účet zaplatí: {random.choice(lidi)}")

ovoce = ["Jahody", "Nektarinky"]
zelenina = ["Špenát", "Kedlubny"]
vnoreny_seznam = [ovoce, zelenina]
print(vnoreny_seznam[0][1])  
