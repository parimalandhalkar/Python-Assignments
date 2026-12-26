def sumOfDigits(no):
    total = 0
    no = abs(no)

    while no > 0:
        digit = no % 10
        total = total + digit
        no = no // 10

    print("Sum of digits:", total)


if __name__ == "__main__":
    a = int(input("Enter a number: "))
    sumOfDigits(a)

#Output
# P:\Python-Assignments\Assignment-11>python sumOfDigits.py
# Enter a number: 12345
# Sum of digits: 15
    