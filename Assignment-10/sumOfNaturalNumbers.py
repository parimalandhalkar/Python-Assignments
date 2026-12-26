
def sumOfNaturalNumbers(no):
    sum=0
    for i in range(1,no+1,1):
        sum = sum+i
    print(sum)    

if __name__ == "__main__":
    a = int(input("Enter first num: "))    
    sumOfNaturalNumbers(a)

#output
# P:\Python-Assignments\Assignment-10>python sumOfNaturalNumbers.py
# Enter first num: 5
# 15

# P:\Python-Assignments\Assignment-10>
# P:\Python-Assignments\Assignment-10>python sumOfNaturalNumbers.py
# Enter first num: 4
# 10
