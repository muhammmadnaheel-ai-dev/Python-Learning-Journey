#Level 1: Beginner
#Student Marks Calculator: Create a program that takes a student's name and marks in five subjects. Calculate the total, percentage, and grade. Store the student's information in a dictionary.



student_name = input("Enter student name: ")

subjects = ["Python", "Math", "English", "Physics", "Computer"]

marks = {}

for subject in subjects:
    score = float(input(f"Enter marks for {subject}: "))
    marks[subject] = score

total = sum(marks.values())
percentage = total / 500 * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

student = {
    "name": student_name,
    "marks": marks,
    "total": total,
    "percentage": percentage,
    "grade": grade
}

print("\n----- Student Report -----")
print("Name:", student["name"])
print("Marks:", student["marks"])
print("Total:", student["total"])
print("Percentage:", student["percentage"], "%")
print("Grade:", student["grade"])











