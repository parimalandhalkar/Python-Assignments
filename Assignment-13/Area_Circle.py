def circle_area(radius):
    return 3.14 * radius ** 2


if __name__ == "__main__":
    r = int(input("Enter a radius: "))
    
    print(f"Area of Circle = {circle_area(r)}")

#Output:
# P:\Python-Assignments\Assignment-13>python Area_Circle.py
# Enter a radius: 10
# Area of Circle = 314.0