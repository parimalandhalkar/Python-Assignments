def isPrime(no):
    if no <= 1:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False

    return True


if __name__ == "__main__":
    a = int(input("Enter a number: "))

    if isPrime(a):
        print(f"{a} is a Prime number")
    else:
        print(f"{a} is not a Prime number")

#Output
# P:\Python-Assignments\Assignment-11>python CheckPrime.py
# Enter a number: 11
# 11 is a Prime number

# P:\Python-Assignments\Assignment-11>
# P:\Python-Assignments\Assignment-11>python CheckPrime.py
# Enter a number: 16
# 16 is not a Prime number        