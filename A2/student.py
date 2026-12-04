class Student:
    def __init__(self, StudentID, StudentName, DegreeProgram):
        self.StudentID = StudentID
        self.StudentName = StudentName
        self.DegreeProgram = DegreeProgram
        self.Courses = []

    def add_course(self, course):
        self.Courses.append(course)

    def display(self):
        print("Student ID:", self.StudentID)
        print("Student Name:", self.StudentName)
        print("Degree Program:", self.DegreeProgram)