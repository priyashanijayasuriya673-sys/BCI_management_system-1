class Department:
    def __init__(self, DepartmentName):
        self.DepartmentName = DepartmentName
        self.students = []
        self.lecturers = []

    def add_student(self, student):
        self.students.append(student)

    def add_lecturer(self, lecturer):
        self.lecturers.append(lecturer)

    def display(self):
        print("Department:", self.DepartmentName)
        print("Students:", len(self.students))
        print("Lecturers:", len(self.lecturers))