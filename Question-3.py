class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("Employee Name:", self.getName())
        print("Employee Age:", self.getAge())
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("Patient Name:", self.getName())
        print("Patient Age:", self.getAge())
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)

ename = input("Enter employee name: ")
eage = int(input("Enter employee age: "))
eid = input("Enter employee ID: ")
dept = input("Enter department: ")

pname = input("Enter patient name: ")
page = int(input("Enter patient age: "))
pid = input("Enter patient ID: ")
disease = input("Enter disease: ")

emp = Employee(ename, eage, eid, dept)
pat = Patient(pname, page, pid, disease)

print("\n--- Employee Details ---")
emp.getEmployeeDetails()
print("\n--- Patient Details ---")
pat.getPatientDetails()
