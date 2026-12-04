class Student:
    def __init__(self, StudentID, RollNo, StudentName, Course):
        self.StudentID = StudentID
        self.RollNo = RollNo
        self.StudentName = StudentName
        self.Course = Course

    def display(self):
        print(self.StudentID, self.RollNo, self.StudentName)