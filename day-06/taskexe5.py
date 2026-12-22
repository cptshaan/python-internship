class OutOfRangeError(Exception):
    pass

while True:
    try:
        user_input = input("Enter a number between 1 and 10: ")
        num = int(user_input)

        if num < 1 or num > 10:
            raise OutOfRangeError("Number is outside the 1 to 10 range.")

        print(f"Valid number entered: {num}")
        break

    except ValueError:
        print("Error: That is not a valid number. Try again.")
    except OutOfRangeError as e:
        print(f"Error: {e} Try again.")