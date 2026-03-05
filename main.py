import random

def main():

#Will list to store all generated dice values

    dice_history = []

    roll_again = "y"

    while roll_again.lower() == "y":
        print("\nRolling the dice...")
        print("Their values are:")

#will roll 3 dice and store them
        round_rolls = []
        for _ in range(3):
            value = random.randint(1, 6)   # correct random function
            round_rolls.append(value)
            dice_history.append(value)
            print(value)

#Will ask user if they want to continue
        roll_again = input("Roll them again? (y = yes): ")

#Will print the full list of numbers, after the lopp ends
    print("\nOutput")
    print("List of all generated numbers:")
    print(dice_history)

# Run the program
main()
