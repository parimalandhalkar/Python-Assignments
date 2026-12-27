divisible_3_5 = lambda num1 : num1 % 3 == 0 and num1 % 5 ==0


if __name__ == "__main__":
    nums=[]
    num = int(input("Enter a count numbers: "))
    for i in range(0, num, 1):
        nums.append(int(input()))

    result = list(filter(divisible_3_5, nums))
    print("Divisible by 3 and 5: ", result)        

#Output:
# P:\Python-Assignments\Assignment-15>python divisible_by_3_5.py
# Enter a count numbers: 5
# 1
# 20
# 3
# 40
# 4
# Divisible by 3 and 5:  []

# P:\Python-Assignments\Assignment-15>python divisible_by_3_5.py
# Enter a count numbers: 5
# 30
# 60
# 5
# 70
# 90
# Divisible by 3 and 5:  [30, 60, 90]