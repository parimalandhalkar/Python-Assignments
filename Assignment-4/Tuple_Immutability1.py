
lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100  # This is valid, as lists are mutable
tpl[0] = 100  # This would raise an error, as tuples are immutable

#Output:
# Traceback (most recent call last):
#   File "P:\Python-Assignments\Assignment-4\Immutability1.py", line 6, in <module>
#     tpl[0] = 100  # This would raise an error, as tuples are immutable
#     ~~~^^^
# TypeError: 'tuple' object does not support item assignment
