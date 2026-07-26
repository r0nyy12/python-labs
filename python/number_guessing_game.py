"""Number Guessing Game"""
"""Import random, use randint for guessing random number"""
"""while loop for infinity loop"""
"""use try, except, ValueError to avoid crash of code"""


import random 
number_to_guess = random.randint(1, 100)

while True:
    try:
        guess = int(input("Guess the number between 1 to 100: "))

        if  guess > number_to_guess:
            print("Too High")
        elif guess < number_to_guess:
            print("Too Low")
        else:
            print("Congratulations! you guess the number")
            break

    except ValueError:
        print("Please enter a valid number between(1-100)")