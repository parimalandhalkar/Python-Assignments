
a = 10
b = 10


print("Memory address of a:", id(a))
print("Memory address of b:", id(b))

c = [ 10 ]
d = [ 10 ]

print("Memory address of c:", id(c))
print("Memory address of d:", id(d))

e = "abc"
f = "abc"

print("Memory address of e:", id(e))
print("Memory address of f:", id(f))

# output:
#Memory address of a: 140715593541168
#Memory address of b: 140715593541168
#Memory address of c: 2508806486784
#Memory address of d: 2508808028416

# Explanation:
# a and b refer to the same integer object.
# c and d refer to two different list objects, even though their contents are identical.

# for a and b, addresses the same:
#  Python uses a technique called Integer Interning.
# CPython typically maintains and reuses integer objects for small integers (commonly -5 to 256).

# for c and d addresses different:
# Because every list creation creates a new list object.
# Even though both lists contain the same value (10), they are separate objects.