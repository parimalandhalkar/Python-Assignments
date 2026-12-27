largest = lambda num1, num2, num3 : num1 if num1>num2 and num1 > num3 else (num2 if num2> num3 else num3) 

if __name__ == "__main__":
    num1 = int(input("Enter a number1: "))
    num2 = int(input("Enter a number2: "))
    num3 = int(input("Enter a number3: "))
    print(f"Largest = {largest(num1, num2, num3 )}")

#Output:
# P:\Python-Assignments\Assignment-14>python Largest.py
# Enter a number1: 12
# Enter a number2: 16
# Enter a number3: 20
# Largest = 20

# P:\Python-Assignments\Assignment-14>python Largest.py
# Enter a number1: 34
# Enter a number2: 21
# Enter a number3: 76
# Largest = 76    