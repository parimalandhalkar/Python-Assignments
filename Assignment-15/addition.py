from functools import reduce
addition = lambda num1, num2 : num1 + num2


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = reduce(addition, nums)
    print("Addition is : ",result)        

#Output:
# Enter a count numbers: 4
# 3
# 5
# 6
# 8
# Addition is :  22
