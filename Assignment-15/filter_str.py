strLength_5 = lambda str1 : len(str1)>5


if __name__ == "__main__":
    stringInput=[]
    num = int(input("Enter a count strings: "))
    for i in range(0, num, 1):
        stringInput.append(input())

    result = list(filter(strLength_5, stringInput))
    print("Result: ",result)        

#Output:
# P:\Python-Assignments\Assignment-15>python filter_str.py
# Enter a count strings: 6
# life
# is
# uncertain
# eat
# desert
# first
# Result:  ['uncertain', 'desert']
