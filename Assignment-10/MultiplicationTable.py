
def multiplicationTable(no):
    for i in range(1,11,1):
        print(f"{no * i}", end=" ")

if __name__ == "__main__":
    a = int(input("Enter first num: "))    
    multiplicationTable(a)

#output
# P:\Python-Assignments\Assignment-10>python MultiplicationTable.py
# Enter first num: 5
# 5 10 15 20 25 30 35 40 45 50
