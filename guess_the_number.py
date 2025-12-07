import random

while True:
    secret_number = random.randint(1, 100)
    guess = None
    while guess != secret_number:
        guess = int(input("Guess a number between 1 and 100: "))
        if guess == secret_number:
            print("Correct! You win!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print("Too low!")
    
    while True:
        choice = input("Press 1 to continue, 0 to quit: ")
        if choice == "1":
            break
        elif choice == "0":
            exit()
        else:
            print("Invalid input. Try again.")
