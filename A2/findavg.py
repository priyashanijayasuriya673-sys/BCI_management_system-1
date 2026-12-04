from student import Student
from course import Course

student1 = Student("101", "Kamal", "BSc Hons in IT")

student1.add_course(Course("C001", "OOP", 3, 85))
student1.add_course(Course("C002", "Database", 3, 72))
student1.add_course(Course("C003", "Web Programming", 2, 65))
student1.add_course(Course("C004", "Computer Architecture", 3, 58))

print("----- Student Details -----")
student1.display()

print()
print("----- Allocated Courses -----")

total_marks = 0
total_points = 0
total_credits = 0

for course in student1.Courses:
    course.display()
    total_marks = total_marks + course.Marks
    total_points = total_points + course.get_grade_point() * course.CreditValue
    total_credits = total_credits + course.CreditValue

average = total_marks / len(student1.Courses)
gpa = total_points / total_credits

print()
print("Average Marks:", average)
print("GPA:", round(gpa, 2))