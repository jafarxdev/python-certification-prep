while True:
    age = int(input("Enter your age (0 to exit): "))

    if age == 0:
        print("Program terminated.")
        break

    elif age < 0 or age > 120:
        print("Invalid age. Please try again.")

    elif age < 18:
        print("Sorry, you are too young to vote.")

    elif age >= 65:
        print("Sorry, you are too old to vote.")

    else:
        print("Congratulations, you are allowed to vote!")