# Student Grade Calculator
# Calculates and prints the grade of each student based on their marks.
 
students = [
    {"Name": "Mohit Yadav", "Age": 25, "Marks": 77},
    {"Name": "Rohit Yadav", "Age": 22, "Marks": 47},
    {"Name": "Ankit Yadav", "Age": 35, "Marks": 67},
]
 
 
def calculate_grade(marks):
    if marks > 100 or marks < 0:
        return "Invalid"
    if marks >= 90:
        return "Grade A"
    elif marks >= 70:
        return "Grade B"
    elif marks >= 50:
        return "Grade C"
    else:
        return "Grade F"
 
 
for student in students:
    grade = calculate_grade(student["Marks"])
    print(student["Name"], "--->", grade)
