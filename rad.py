import random

lowest_num=1
highest_num=100
answer=random.randint(lowest_num,highest_num)
guesses=0
is_running=True

print("Guess a number between 1 and 100")
print(f"The answer is between {lowest_num} and {highest_num}")

while is_running:
    guess=int(input("Enter your guess: "))
    if guess=="q":
        is_running=False
    elif guess==answer:
        print("You got it!")
        is_running=False
    elif guess<answer:
        print("Too low")
    elif guess>answer:
        print("Too high")    
    guesses=guesses+1

print(f"You got it in {guesses} guesses")

