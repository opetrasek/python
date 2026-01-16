
vyska = float(input("Zadej výšku v metrech: "))
hmotnost = float(input("Zadej hmotnost v kg: "))
bmi = hmotnost / (vyska ** 2)
print(f"tvoje BMI je: {bmi:.1f}")  

if bmi <= 18:
    print("Máš podváhu")
elif bmi >= 18 and bmi<= 24.9:
    print("Máš ideální váhu")
elif bmi >= 25 and bmi<=29.9:
    print("Máš nadváhu")
elif bmi >= 30 and bmi <=34.9:
    print("Obezita 1.stupně")
elif bmi >= 35 and bmi <=39.9:
    print("Obezita 2.stupně")
else:
    print("Obezita 3.stupně")