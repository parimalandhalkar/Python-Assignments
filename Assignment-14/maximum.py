
maximum = lambda num1, num2 : num1 if num1 >num2 else num2

# maximum1 = lambda num1, num2 : max(num1, num2)

if __name__ == "__main__":
    num1 = int(input("Enter a number1: "))
    num2 = int(input("Enter a number2: "))
    print(f"Maximum = {maximum(num1, num2)}")

#Output:
# Enter a number1: 12
# Enter a number2: 14
# Maximum = 14