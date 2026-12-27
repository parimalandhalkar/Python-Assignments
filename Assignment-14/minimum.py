
minimum = lambda num1, num2 : num1 if num1 < num2 else num2


if __name__ == "__main__":
    num1 = int(input("Enter a number1: "))
    num2 = int(input("Enter a number2: "))
    print(f"Minimum = {minimum(num1, num2)}")

#Output:
# Enter a number1: 14
# Enter a number2: 40
# Minimum = 14

