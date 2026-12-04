from employee import AcademicEmployee, NonAcademicEmployee

academic = AcademicEmployee("A001", "Dr. Nimal", 120000, 25000, 15000)
non_academic = NonAcademicEmployee("N001", "Mr. Silva", 80000, 10, 500, 8000)

print("----- Academic Employee -----")
academic.display()

print()
print("----- Non-Academic Employee -----")
non_academic.display()