# Question 1 Generate a random number between 1 and 100 and let the user guess until they find the correct number.

import random

secret_num = random.randint(1,10)
count = 0 

while True:
    guess = int(input("Enter value Between 1 to 100 for guess"))
    count +=1
    if guess > secret_num:
        print("Value high")
    elif guess < secret_num:
        print("value small")
    else:
        print(f"Congratulations! You guessed the correct number {secret_num} in {count} tries.")


#Question 2 