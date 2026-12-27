def binary(num):
    result = ""

    if num == 0:
        return "0"

    while num > 0:
        rem = num % 2
        result = str(rem) + result
        num = num // 2

    return result


if __name__ == "__main__":
    n = int(input("Enter a number: "))
    print(binary(n))

#Output:
# P:\Python-Assignments\Assignment-13>python BinaryEquivalent.py
# Enter a number: 8
# 1000

# P:\Python-Assignments\Assignment-13>python BinaryEquivalent.py
# Enter a number: 11
# 1011