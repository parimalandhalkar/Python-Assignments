def isPalindrome(no):
    original = no
    reverse = 0

    no = abs(no)

    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10

    return original == reverse


if __name__ == "__main__":
    a = int(input("Enter a number: "))

    if isPalindrome(a):
        print(f"{a} is a Palindrome")
    else:
        print(f"{a} is not a Palindrome")

#output:
# P:\Python-Assignments\Assignment-11>python Palindrome.py
# Enter a number: 1234321
# 1234321 is a Palindrome

# P:\Python-Assignments\Assignment-11>python Palindrome.py
# Enter a number: 12344321
# 12344321 is a Palindrome

# P:\Python-Assignments\Assignment-11>python Palindrome.py
# Enter a number: 12345
# 12345 is not a Palindrome
