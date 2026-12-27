
def DisplayGrade(marks):
    if marks < 50:
        print("Fail")
    elif marks>=50 and marks < 60:
        print("Second Class")
    elif marks>=50 and marks < 60:
        print("Second Class")
    elif marks>=60 and marks < 75:
        print("First Class")        
    else:
        print("Distinction")        

if __name__ == "__main__":
    marks = int(input("Enter a Marks: "))
    DisplayGrade(marks)

#Output:
# P:\Python-Assignments\Assignment-13>python DisplayGrade.py
# Enter a Marks: 74
# First Class

# P:\Python-Assignments\Assignment-13>python DisplayGrade.py
# Enter a Marks: 76
# Distinction

# P:\Python-Assignments\Assignment-13>python DisplayGrade.py
# Enter a Marks: 60
# First Class