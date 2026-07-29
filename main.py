# Student Attendance Manager

# Store student names
students = []

# Store attendance status
attendance = []

# Enter number of students
n = int(input("Enter Number of Students: "))

# Get student names
for i in range(n):
    name = input("Enter Student Name: ")
    students.append(name)

print("\nMark Attendance")
print("P = Present")
print("A = Absent\n")

# Mark attendance
for i in range(n):
    status = input("Enter Attendance for " + students[i] + " (P/A): ")
    attendance.append(status)

# Display attendance report
print("\n----- Attendance Report -----")

for i in range(n):

    if attendance[i] == "P" or attendance[i] == "p":
        print(students[i], "- Present")

    else:
        print(students[i], "- Absent")