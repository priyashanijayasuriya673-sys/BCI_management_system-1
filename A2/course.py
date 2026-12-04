class Course:
    def __init__(self, CourseCode, CourseName, CreditValue, Marks):
        self.CourseCode = CourseCode
        self.CourseName = CourseName
        self.CreditValue = CreditValue
        self.Marks = Marks

    def get_grade_point(self):
        if self.Marks >= 80:
            return 4.0
        elif self.Marks >= 70:
            return 3.0
        elif self.Marks >= 60:
            return 2.0
        elif self.Marks >= 50:
            return 1.0
        else:
            return 0.0

    def display(self):
        print(self.CourseCode, self.CourseName, "Credits:", self.CreditValue, "Marks:", self.Marks)