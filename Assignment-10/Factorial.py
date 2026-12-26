
def factorial(no):
    res = 1
    for i in range(1,no+1,1):
        res = res * i

    print(f"{res}", end=" ")

if __name__ == "__main__":
    a = int(input("Enter first num: "))    
    factorial(a)

#output
# P:\Python-Assignments\Assignment-10>python Factorial.py
# Enter first num: 5
# 120
# P:\Python-Assignments\Assignment-10>python Factorial.py
# Enter first num: 4
# 24