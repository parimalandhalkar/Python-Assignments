def printRange(a):
    for i in range(1, a+1,1):
        print(f"{i}", end=" ")

if __name__ == "__main__":
    a = int(input("Enter a Num: "))
    printRange(a)

#output:
# P:\Python-Assignments\Assignment-12>python PrintRange.py
# Enter a Num: 5
# 1 2 3 4 5
# P:\Python-Assignments\Assignment-12>python PrintRange.py
# Enter a Num: 10
# 1 2 3 4 5 6 7 8 9 10
