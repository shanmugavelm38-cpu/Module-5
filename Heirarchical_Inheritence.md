# Hierarchical Inheritance in Python

This Python project demonstrates **Hierarchical Inheritance** using a base class `Details` and two derived classes `Employee` and `Patient`. The program collects and displays details for both employees and patients.

## 🎯 Aim

To write a Python program that uses **Hierarchical Inheritance** to input and display **Employee** and **Patient** details.

## 📘 Description

- **Base Class:** `Details`
  - Stores common attributes: `name`, `age`
  - Provides methods: `getName()`, `getAge()`

- **Derived Class 1:** `Employee`
  - Inherits from `Details`
  - Adds: `employee_id`, `department`
  - Method: `getEmployeeDetails()`

- **Derived Class 2:** `Patient`
  - Inherits from `Details`
  - Adds: `patient_id`, `disease`
  - Method: `getPatientDetails()`

## 🧠 Algorithm

1. Create base class `Details` with common attributes.
2. Create `Employee` class extending `Details`, adding employee-specific data.
3. Create `Patient` class extending `Details`, adding patient-specific data.
4. Get user input for employee and patient data.
5. Display collected information using class methods.

## Program

```python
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
```

## Sample Output

```
Enter employee name: Arun
Enter employee age: 28
Enter employee ID: E101
Enter department: CSE
Enter patient name: Priya
Enter patient age: 34
Enter patient ID: P202
Enter disease: Fever

--- Employee Details ---
Employee Name: Arun
Employee Age: 28
Employee ID: E101
Department: CSE

--- Patient Details ---
Patient Name: Priya
Patient Age: 34
Patient ID: P202
Disease: Fever
```

![Question-3 Output](Screenshots/Question-3.png)

