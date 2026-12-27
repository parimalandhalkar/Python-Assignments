
def isPerfect(num):
    total =0
    for i in range(1,num,1):
        if num % i == 0:
            total = total + i

    if total == num:
        return f"{num} is Perfect Number"
    else:
        return f"{num} is Not Perfect Number"

if __name__ == "__main__":
    a = int(input("Enter a Number: "))
    
    print(f"{isPerfect(a)}")

#Output:
# P:\Python-Assignments\Assignment-13>python PerfectNumber.py
# Enter a Number: 11
# 11 is Not Perfect Number

# P:\Python-Assignments\Assignment-13>python PerfectNumber.py
# Enter a Number: 6
# 6 is Perfect Number

# P:\Python-Assignments\Assignment-13>python PerfectNumber.py
# Enter a Number: 28
# 28 is Perfect Number