class Lecturer:
    def __init__(self, LecturerID, LecturerName, Course):
        self.LecturerID = LecturerID
        self.LecturerName = LecturerName
        self.Course = Course

    def display(self):
        print(self.LecturerID, self.LecturerName, "teaches", self.Course.CourseName)