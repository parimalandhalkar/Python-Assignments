def countDigits(no):
    count = 0

    if no == 0:
        return 1

    no = abs(no)

    while no > 0:
        no = no // 10  #  //  Floor division (removes the last digit for positive integers).
        count += 1

    print("Number of digits:", count)


if __name__ == "__main__":
    a = int(input("Enter a number: "))
    countDigits(a)

#output
# P:\Python-Assignments\Assignment-11>python CountDigits.py
# Enter a number: 123456
# Number of digits: 6    