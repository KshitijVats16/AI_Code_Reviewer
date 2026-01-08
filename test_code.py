# Bad Python Example
import os

def check_password(user_input):
    # RISK: Hardcoded password (Security Smell)
    password = "Admin123_Secret_Password"
    if user_input == password:
        return True
    else:
        return False

def calculate(a, b):
    # RISK: No error handling for division by zero (Logic Smell)
    return a / b

print(calculate(10, 0))