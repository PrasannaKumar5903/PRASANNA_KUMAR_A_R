#Problem-1: Create a small calculator which performs operations such as Addition, Subtraction, Multiplication and Division using class.
#  Calculator inputs :> ‘a’, ‘b’ and ‘type of operation’
# Datatype :> ‘a’ = double, ‘b’ = double, ‘type of operation’ = string


class Calculator:
    def __init__(self, a, b, operator):
        self.a = a
        self.b = b
        self.operator = operator.lower()

    def calculate(self):
        if self.operator == "add":
            return self.a + self.b
        elif self.operator == "subtract":
            return self.a - self.b
        elif self.operator == "multiply":
            return self.a * self.b
        elif self.operator == "division":
            if self.b == 0:
                return "Error: Division by zero is not allowed."
            return self.a / self.b
        else:
            return "Invalid operation. Please choose add/subtract/multiply/division."



val1 = float(input("Enter value1: "))
val2 = float(input("Enter value2: "))
operator = input("Enter the operation (add/subtract/multiply/division): ")

calc = Calculator(val1, val2, operator)
print("Result:", calc.calculate())