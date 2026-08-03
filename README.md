# Student Grade Calculator

Python project to calculate student grades using functions, loops, and conditional statements.

## Overview

This script takes a list of students with their name, age, and marks, and calculates a letter grade for each student based on the following criteria:

| Marks Range | Grade |
|---|---|
| 90 - 100 | Grade A |
| 70 - 89 | Grade B |
| 50 - 69 | Grade C |
| Below 50 | Grade F |
| Above 100 or below 0 | Invalid |

## Sample Data

```python
students = [
    {"Name": "Mohit Yadav", "Age": 25, "Marks": 77},
    {"Name": "Rohit Yadav", "Age": 22, "Marks": 47},
    {"Name": "Ankit Yadav", "Age": 35, "Marks": 67},
]
```

## How to Run

```bash
python student_grade_calculator.py
```

## Sample Output

```
Mohit Yadav ---> Grade B
Rohit Yadav ---> Grade F
Ankit Yadav ---> Grade C
```

## Requirements

- Python 3.x
- No external libraries required

## Concepts Used

- Functions
- Lists and dictionaries
- `for` loops
- Conditional statements (`if`/`elif`/`else`)
