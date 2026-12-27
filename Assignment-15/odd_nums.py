even_nums = lambda num1 : num1 % 2 != 0


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = list(filter(even_nums, nums))
    print("Odd Numbers: ",result)        

#Output:
# P:\Python-Assignments\Assignment-15>python odd_nums.py
# Enter a count numbers: 5
# 3
# 5
# 6
# 8
# 90
# Odd Numbers:  [3, 5]