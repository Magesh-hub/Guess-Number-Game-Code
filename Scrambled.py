import random

def thetext(text):
    text = ''
    for letter in text:
        if letter >= 'A' and letter <= 'Z':
            number = ord(letter)
            small_number = number + 32
            small_letter = chr(small_number)
            text = text + small_letter
        else:
            final_text = final_text + letter
    return text

words = ['Python', 'Guvi', 'Automation', 'Java', 'Pytest', 'Selenium']

print("Unscramble the letters to guess the correct word.\n")

random.shuffle(words)

for word in words:
    letters = list(word)
    random.shuffle(letters)
    rearranged = ''
    for l in letters:
        rearranged = rearranged + l

    print("Rearranged word:", rearranged)
    while True:
        user_input = input("Please guess the word-")
        if thetext(user_input) == thetext(word):
            print("Correct!\n")
            break
        else:
            print("The guessed word is wrong")