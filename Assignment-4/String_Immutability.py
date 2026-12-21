
s = "Python"

print(id(s))  

s = s + "3"
print(id(s))

# Output:

# 2788462622448
# 2788462852976

# The memory address changes because Python creates a new string object when we concatenate strings. 
# It does not modify the existing string object.