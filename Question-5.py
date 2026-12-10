class Calculation1:
    def Summation(self, a, b):
        return a + b

class Calculation2:
    def Subtraction(self, a, b):
        return a - b

class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        return a / b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

d = Derived()
print("Addition:", d.Summation(a, b))
print("Subtraction:", d.Subtraction(a, b))
print("Division:", d.Division(a, b))
