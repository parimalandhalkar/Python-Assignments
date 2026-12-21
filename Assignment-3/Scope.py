def fun():
    x = 10
    print(x)

fun()
print(x)  # This will raise an error because x is not defined in this scope    

#Output:
# 10
# Traceback (most recent call last):
#   File "P:\Python-Assignments\Assignment-3\Scope.py", line 6, in <module>
#     print(x)  # This will raise an error because x is not defined in this scope
#           ^
# NameError: name 'x' is not defined