"""
DAY 1 ASSIGNMENT

Create a Student Profile System
"""

print("=" * 50)
print("STUDENT PROFILE SYSTEM")
print("=" * 50)

name = input("Enter student name: ")
age = int(input("Enter age: "))
course = input("Enter course: ")

skill1 = input("Enter first skill: ")
skill2 = input("Enter second skill: ")
skill3 = input("Enter third skill: ")

skills = [skill1, skill2, skill3]

student = {
    "name": name,
    "age": age,
    "course": course,
    "skills": skills
}

print("\nSTUDENT PROFILE")
print(f"Name: {student['name']}")
print(f"Age: {student['age']}")
print(f"Course: {student['course']}")
print(f"Skills: {student['skills']}")