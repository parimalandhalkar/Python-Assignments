
def printAllEvens(no):
    res = 1
    for i in range(1,no+1,1):
        if i % 2 ==0:
            print(f"{i}", end=" ")

if __name__ == "__main__":
    a = int(input("Enter first num: "))    
    printAllEvens(a)


#output
# P:\Python-Assignments\Assignment-10>python AllEvens.py
# Enter first num: 10
# 2 4 6 8 10
# P:\Python-Assignments\Assignment-10>python AllEvens.py
# Enter first num: 20
# 2 4 6 8 10 12 14 16 18 20
