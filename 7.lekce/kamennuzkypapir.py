import random
rock = 0
paper = 1
scissors = 2

výhra = 0
prohra = 0
celkem = 0
game_images = [rock, paper, scissors]
user_choice = int(input(
    "Co si vybereš? Napiš 0 pro kámen, 1 pro papír nebo 2 pro nůžky: "
))

computer_choice = random.randint(0, 2)

if user_choice < 0 or user_choice > 2:
    print("Zadal(a) jsi neplatné číslo. Prohráváš.")
    celkem +=1
else:
    print("Tvoje volba:")
    print(game_images[user_choice])

    print("Počítač si vybral:")
    print(game_images[computer_choice])

    if user_choice == computer_choice:
        print("Remíza!")
        celkem +=1
    elif user_choice == 0 and computer_choice == 2:
        print("Kámen tupí nůžky. Vyhráváš!")
        celkem +=1
        výhra +=1
    elif user_choice == 2 and computer_choice == 1:
        print("Nůžky přestřihnou papír. Vyhráváš!")
        celkem +=1
        výhra +=1
    elif user_choice == 1 and computer_choice == 0:
        print("Papír přikryje kámen. Vyhráváš!")
        celkem +=1
        výhra +=1
    else:
        print("Prohráváš.")
        celkem +=1
        prohra +=1

print(f"Výhry: {výhra}, Prohry:{prohra}, celkem her:{celkem}")
