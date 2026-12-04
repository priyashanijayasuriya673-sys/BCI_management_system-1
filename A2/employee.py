class Employee:
    def __init__(self, EmployeeID, EmployeeName, BasicSalary):
        self.EmployeeID = EmployeeID
        self.EmployeeName = EmployeeName
        self.BasicSalary = BasicSalary

    def calculate_salary(self):
        return self.BasicSalary

    def display(self):
        print("Employee ID:", self.EmployeeID)
        print("Employee Name:", self.EmployeeName)
        print("Basic Salary:", self.BasicSalary)


class AcademicEmployee(Employee):
    def __init__(self, EmployeeID, EmployeeName, BasicSalary, AcademicAllowance, ResearchAllowance):
        super().__init__(EmployeeID, EmployeeName, BasicSalary)
        self.AcademicAllowance = AcademicAllowance
        self.ResearchAllowance = ResearchAllowance

    def calculate_salary(self):
        return self.BasicSalary + self.AcademicAllowance + self.ResearchAllowance

    def display(self):
        super().display()
        print("Academic Allowance:", self.AcademicAllowance)
        print("Research Allowance:", self.ResearchAllowance)
        print("Total Monthly Salary:", self.calculate_salary())


class NonAcademicEmployee(Employee):
    def __init__(self, EmployeeID, EmployeeName, BasicSalary, OvertimeHours, OvertimeRate, ServiceAllowance):
        super().__init__(EmployeeID, EmployeeName, BasicSalary)
        self.OvertimeHours = OvertimeHours
        self.OvertimeRate = OvertimeRate
        self.ServiceAllowance = ServiceAllowance

    def calculate_salary(self):
        return self.BasicSalary + (self.OvertimeHours * self.OvertimeRate) + self.ServiceAllowance

    def display(self):
        super().display()
        print("Overtime Hours:", self.OvertimeHours)
        print("Overtime Rate:", self.OvertimeRate)
        print("Service Allowance:", self.ServiceAllowance)
        print("Total Monthly Salary:", self.calculate_salary())