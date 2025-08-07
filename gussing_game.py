import random

totalNumberOfWin = 0
totalNumberOfLose = 0

while True:
    choice_input = input("Enter random number 1 to 5:")
    ran = random.randint(1, 5)

    if choice_input.strip() == "":
        print("Empty choice!")
        continue

    choice = int(choice_input)
    try:
        if choice < 1 or choice > 5:
            print("Random number must be between 1 to 5")
            continue
    except ValueError:
        print("Invalid choice", choice)

    if choice == ran:
        totalNumberOfWin += 1
        print("You won!")

    else:
        totalNumberOfLose += 1
        print(f"You lost! Random number is {ran}")

    if totalNumberOfWin == 5:
        break


print("\n-----Final Results-----")
print(f"Total number of win: {totalNumberOfWin}")
print(f"Total number of lose: {totalNumberOfLose}")
print(f"Total try = {totalNumberOfWin + totalNumberOfLose}")
