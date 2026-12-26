def divisibleBy_3_5(no):
    if no%3==0 and no%5 ==0:
        print("Divivsible by 3 and 5")
    else:
        print("NOT Divivsible by 3 and 5")

if __name__ == "__main__":
    a = int(input("Enter first num: "))    
    divisibleBy_3_5(a)

#Output
# P:\Python-Assignments\Assignment-9>python DivisibleBy3_and_5.py
# Enter first num: 15
# Divivsible by 3 and 5


# P:\Python-Assignments\Assignment-9>python DivisibleBy3_and_5.py
# Enter first num: 23
# NOT Divivsible by 3 and 5

# P:\Python-Assignments\Assignment-9>python DivisibleBy3_and_5.py
# Enter first num: 30
# Divivsible by 3 and 5
