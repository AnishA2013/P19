age = str(input("What is your age? "))

try:
    for i in range(len(age)):
        if age[i] not in "0123456789":
            raise ValueError("Invalid input. Please enter an integer for age.")
    age = int(age)

    if age < 0:
        raise ValueError("Age cannot be negative.")

    if age % 2 == 0:
        print("Your age is even.")
    else:
        print("Your age is odd.")
except ValueError as e:
    print(e)
finally:
    print("Thank you for using the age counter.")