
even_odd = lambda num  :  num % 2 ==0 


if __name__ == "__main__":
    num1 = int(input("Enter a number: "))
    
    print(f"{even_odd(num1)}")

#Output:
# P:\Python-Assignments\Assignment-14>python even_odd.py
# Enter a number: 13
# False

# P:\Python-Assignments\Assignment-14>python even_odd.py
# Enter a number: 18
# True

