import random
fruits = ["orange", "peach", "banana", "pear", "grape", "pineapple", "apple"]
countries = ["ukraine", "france", "japan", "brazil", "canada", "italy", "germany"]
professions = ["doctor", "teacher", "engineer", "artist", "pilot", "chef", "writer"]
nature = ["mountain", "river", "ocean", "forest", "storm", "sun", "cloud"]
name=input("enter your name: ")
print("choose theme")
print("1:fruits(easy)")
print("2:countries")
print("3:professions")
print("4:nature")
print("5:show scores")
a=int(input("1-5: "))
if a==1:
    words=fruits
elif a==2:
    words=countries
elif a==3:
    words=professions
elif a==4:
    words=nature
elif a==5:
    with open("scores.txt", "r", encoding="utf-8") as f:
        content = f.read()  # Зчитуємо весь текст із файлу
        print(content)
    exit()
word = random.choice(words)

guessed_letters = set()
correct_tries=0
incorrect_tries=0
while True:
    display_word = ""
    for c in word:
        if c in guessed_letters:
            display_word += c + " "
        else:
            display_word += "_ "

    print("\nword:", display_word)

    if "_" not in display_word:
        print("You win")
        with open("scores.txt", "a", encoding="utf-8") as f:
            f.write(f"\n{name} guessed word {word} with {correct_tries} correct tries and {incorrect_tries} incorrect tries\n")

        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("1 letter at a time")
        continue

    if guess in guessed_letters:
        print("you used this letter")
        continue

    guessed_letters.add(guess)

    if guess in word:
        print(f"correct letter '{guess}' is in word")
        correct_tries+=1
    else:
        print("incorrect letter")
        incorrect_tries+=1