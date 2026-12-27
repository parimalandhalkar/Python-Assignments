from functools import reduce

even_nums = lambda num1 : num1 % 2 == 0
count_nums = lambda nums : len(nums)


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    even_nums = list(filter(even_nums, nums))
    print("Even Numbers: ", even_nums)    
    print("Even Numbers count is : ",count_nums(even_nums))        

#Output:
# P:\Python-Assignments\Assignment-15>python count_even_nums.py
# Enter a count numbers: 6
# 4
# 6
# 8
# 3
# 2
# 9
# Even Numbers:  [4, 6, 8, 2]
# Even Numbers count is :  4

# P:\Python-Assignments\Assignment-15>python count_even_nums.py
# Enter a count numbers: 7
# 44
# 5
# 66
# 8
# 7
# 9
# 1
# Even Numbers:  [44, 66, 8]
# Even Numbers count is :  3