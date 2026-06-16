class School:
    def insfrastructure(self):
        print("insfrastructure")
class Department(School):
    def department_name(self):
        print("department name")
class Classroom(Department):
    def classroom_name(self):
        print("classroom name")
s=Classroom()
s.insfrastructure()
s.department_name()
s.classroom_name()

