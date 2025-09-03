import random

print("Let's play a number guess game")
min_num = input("Lower Number - ")
max_num = input("Highest Number -  ")
min_num = int(min_num)
max_num = int(max_num)
hidden_num = random.randint(min_num, max_num)
print("Picked a number from", min_num, "to", max_num)
while True:
    user_input = input("Guess the number-")
    user_input = int(user_input)

    if user_input == hidden_num:
        print("You got it! The number was", hidden_num)
        break
    else:
        if user_input < hidden_num:
            print("The guessed number is too low")
        else:
            print("The guessed number is too low")