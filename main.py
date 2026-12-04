from student import Student
from course import Course


oop = Course("OOP", "001", "3 Months")
aes = Course("AES", "002", "3 Months")
jpd = Course("JPD", "003", "3 Months")


student1 = Student("101", "1", "Kamal", [oop, aes, jpd])
student2 = Student("102", "2", "Nimali", [oop, aes, jpd])
student3 = Student("103", "3", "Saman", [oop, aes, jpd])


students = [student1, student2, student3]


studentMarks = [
    [80, 70, 90],
    [60, 75, 85],
    [90, 85, 95]
]


for i in range(3):

    total = 0

    print("Student Name:", students[i].StudentName)

    for j in range(3):
        print(students[i].Course[j].CourseName, "=", studentMarks[i][j])
        total = total + studentMarks[i][j]

    average = total / 3

    print("Average =", average)
    print()