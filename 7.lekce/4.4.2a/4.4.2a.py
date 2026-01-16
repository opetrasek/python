import random
word_list = ["jablko", "míč", "bazén"]
chosen_word = random.choice(word_list)
guess = input("Hádej písmeno: ")
for letter in chosen_word:
    if letter == guess:
        print("Správně")
    else:
        print("Špatně")


print(chosen_word)         