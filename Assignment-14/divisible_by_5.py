
even_odd = lambda num  :  num % 5 ==0 


if __name__ == "__main__":
    num1 = int(input("Enter a number: "))
    
    print(f"{even_odd(num1)}")

#Output:
# P:\Python-Assignments\Assignment-14>python divisible_by_5.py
# Enter a number: 12
# False

# P:\Python-Assignments\Assignment-14>python divisible_by_5.py
# Enter a number: 100
# True

# P:\Python-Assignments\Assignment-14>python divisible_by_5.py
# Enter a number: 45
# True