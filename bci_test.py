from student import Student
from course import Course
from lecturer import Lecturer
from department import Department

oop = Course("OOP", "001", "3 Months")
aes = Course("AES", "002", "3 Months")

lecturer1 = Lecturer("L01", "Mr. Perera", oop)
lecturer2 = Lecturer("L02", "Ms. Silva", aes)

student1 = Student("101", "1", "Kamal", [oop, aes])
student2 = Student("102", "2", "Nimali", [oop, aes])

it_dept = Department("Information Technology")
it_dept.add_student(student1)
it_dept.add_student(student2)
it_dept.add_lecturer(lecturer1)
it_dept.add_lecturer(lecturer2)

it_dept.display()
lecturer1.display()
lecturer2.display()