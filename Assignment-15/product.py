from functools import reduce
product = lambda num1, num2 : num1 * num2


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = reduce(product, nums)
    print("Product is : ",result)        

#Output:
# P:\Python-Assignments\Assignment-15>python product.py
# Enter a count numbers: 5
# 2
# 3
# 4
# 5
# 6
# Product is :  720
