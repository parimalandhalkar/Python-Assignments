from functools import reduce
maximum = lambda num1, num2 : max(num1,num2)


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = reduce(maximum, nums)
    print("Maximum is : ",result)        

#Output
# P:\Python-Assignments\Assignment-15>python maximum.py
# Enter a count numbers: 4
# 5
# 6
# 23
# 76
# Maximum is :  76
