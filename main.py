import random
n = random.randint(1, 100)

a = -1
guesses = 0
while a != n:
    guesses += 1
    a = int(input("Enter a number between 1 and 100: "))
    
    if a < n:
        print("Too low!")
    else:
        print("Too high!")

print(f"Congratulations! You've guessed the number {n} in {guesses} tries.")
    