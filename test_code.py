
import os

def check_password(user_input):
    
    password = "Admin123_Secret_Password"
    if user_input == password:
        return True
    else:
        return False

def calculate(a, b):
    
    return a / b

print(calculate(10, 0))