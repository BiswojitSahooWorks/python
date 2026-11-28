student_name = "Biswojit"
age = 23
mark = 85
attendance = 65
fees_paid = True
project_completed = True

if mark >= 40:
    print("Student Passed")

if attendance >= 75:
    print("Good Attendance")
else:
    print("Low Attendance")

if mark >= 90:
    print("Grade A+")
elif mark >= 80:
    print("Grade A")
elif mark >= 70:
    print("Grade B")
elif mark >= 60:
    print("Grade C")
else:
    print("Grade D")

if mark >= 75 and attendance >= 45:
    print("Eligible for internsheep")

if mark >= 40:
    if attendance >= 65:
        print("Eligible for Final Examination")

if mark >= 80 or attendance >= 95:
    print("Student is eligible for a Project")

