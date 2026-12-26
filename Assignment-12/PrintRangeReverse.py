def printRangeReverse(a):
    str=""
    while a>0:
        print(f"{a}", end=" ")
        a= a-1

if __name__ == "__main__":
    a = int(input("Enter a Num: "))
    printRangeReverse(a)

#output:
# P:\Python-Assignments\Assignment-12>python PrintRangeReverse.py
# Enter a Num: 5
# 5 4 3 2 1
