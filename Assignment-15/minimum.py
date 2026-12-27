from functools import reduce
maximum = lambda num1, num2 : min(num1,num2)


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = reduce(maximum, nums)
    print("Minimum is : ",result)        

#Output
# P:\Python-Assignments\Assignment-15>python minimum.py
# Enter a count numbers: 5
# 54
# 67
# 32
# 90
# 51
# Minimum is :  32
