class Course:
    def __init__(self, CourseName, CourseID, Duration):
        self.CourseName = CourseName
        self.CourseID = CourseID
        self.Duration = Duration

    def display(self):
        print(self.CourseName, self.CourseID, self.Duration)