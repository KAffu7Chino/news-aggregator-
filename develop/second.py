import random

answer = random.randint(1, 100)
guess = None

while guess != answer:
    guess = int (input("guess a numer from 1 to 100?"))
    if guess > answer:
        print("bigger")
    elif guess < answer:
        print("smaller")
    else:
        print("bingo!")

