def reverseNumber(no):
    reverse = 0

    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10

    print("Reverse:", reverse)


if __name__ == "__main__":
    a = int(input("Enter a number: "))
    reverseNumber(a)

#Output:
# P:\Python-Assignments\Assignment-11>python printRevers.py
# Enter a number: 123456
# Reverse: 654321
