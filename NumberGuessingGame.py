import random
number= random.randint(1,100)
guess = 0
while guess != number:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < number:
       print("Guess higher!")
    elif guess > number:
       print("Guess lower!")
    else:
       print("Congratulations! You guessed the number!")
