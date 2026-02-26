import random

words = [
    "apple", "banana", "computer", "school", "keyboard",
    "python", "monitor", "window", "camera", "bottle",
    "orange", "pencil", "planet", "guitar", "football",
    "internet", "notebook", "speaker", "science", "program"
]

palabras_juego = random.sample(palabras, 15)

errores = 0
correctas = 0
total = len(palabras_juego)

print("Typing Test Started!")
print("----------------------")

for i in range(total):
    print("Word", i + 1, "of", total, ":", palabras_juego[i])
    user_input = input("Type the word: ")

    if user_input == palabras_juego[i]:
        print("Correct!\n")
        correctas = correctas + 1
    else:
        print("Incorrect!\n")
        errores = errores + 1

accuracy = (correctas / total) * 100

print("Test Finished!")
print("Total Mistakes:", errores)
print("Accuracy:", round(accuracy, 2), "%")
#finish(: )