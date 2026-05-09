students = [
    {"Name" : "Mohit Yadav","Age" : 25, "Marks": 77},
    {"Name" : "Rohit Yadav","Age" : 22, "Marks": 47},
    {"Name" : "Ankit Yadav","Age" : 35, "Marks": 67},
]

def calculate_grade(Marks):
    if Marks > 100 or Marks < 0:
        return "Invalid"
    if Marks >= 90:
        return "Grade A"
    elif Marks >= 70:
        return "Grade B"
    elif Marks >= 50 :
        return "Grade C"
    else:
        return "Grade F"
    
for student in students:
     grade = calculate_grade(student["Marks"])
     print(student["Name"], "--->", grade)