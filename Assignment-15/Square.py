square = lambda num1 : num1 ** 2


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = list(map(square, nums))
    print(result)        

#Output:
# Enter a count numbers: 3
# 1
# 2
# 3
# [1, 4, 9]

# P:\Python-Assignments\Assignment-15>python Square.py
# Enter a count numbers: 4
# 3
# 4
# 5
# 6
# [9, 16, 25, 36]