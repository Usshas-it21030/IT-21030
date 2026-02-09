

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Cannot divide by zero"
    return x / y

def modulus(x, y):
    return x % y

def square(x):
    return x * x


print("Addition:", add(5, 3))
print("Subtraction:", subtract(10, 4))
print("Multiplication:", multiply(6, 7))
print("Division:", divide(20, 5))
print("Modulus:", modulus(10, 3))
print("Square:", square(5))
