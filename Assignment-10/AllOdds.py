
def printAllOdds(no):
    res = 1
    for i in range(1,no+1,1):
        if i % 2 != 0:
            print(f"{i}", end=" ")

if __name__ == "__main__":
    a = int(input("Enter first num: "))    
    printAllOdds(a)


#output
# P:\Python-Assignments\Assignment-10>python AllOdds.py
# Enter first num: 10
# 1 3 5 7 9
# P:\Python-Assignments\Assignment-10>python AllOdds.py
# Enter first num: 20
# 1 3 5 7 9 11 13 15 17 19
