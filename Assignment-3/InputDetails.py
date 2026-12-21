import sys

def function(age):
    
    print("type is:",   type(age))
    print("memory address is:", id(age))
    print("size is:", sys.getsizeof(age))

a = int(input("Enter your age: "))
function(a)

# Output:
# Enter your age: 34
# type is: <class 'int'>
# memory address is: 140715270777136
# size is: 28