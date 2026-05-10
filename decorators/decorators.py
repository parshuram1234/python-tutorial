# Decorator in Python
# Basic syntax in decorator
def decorator_function(original_function):
    def wrapper_function():
        print("Code to execute before the original function.")
        original_function()
        print("Code to execute after the original function.")
    return wrapper_function

@decorator_function
def say_hello():
    print("Hello, Python!")

say_hello()

print('-------------------------------------------------------------------------------------------------')

# Decorator with Arguments (*args, **kwargs)
def decorator_name(func):
    def wrapper(*args, **kwargs):
        print("Code to execute Before the original function run.")
        result = func(*args, **kwargs)
        print("Code to execute After the original function run.")
        return result
    return wrapper

@decorator_name
def add(a, b):
    return a + b

print(add(2,3))

print('-------------------------------------------------------------------------------------------------')

"""
Why We Use Decorators:
Decorators are used when we want to
1. Reuse common logic
2. Avoid duplicate code
3. Add features dynamically
4. Add logging/security/timing etc
"""

"""
Real-World Scenarios
1. Login Authentication (Web Apps)
Scenario: Only logged-in users can access dashboard.
"""

def login_required(func):
    def wrapper(user):
        if user["is_logged_in"]:
            return func(user)
        else:
            print("Please login first")

    return wrapper

@login_required
def dashboard(user):
    print("Welcome to dashboard")

user1 = {'name': 'Parshuram', 'is_logged_in': True}
user2 = {'name': 'Prince', 'is_logged_in': False}

dashboard(user1)
dashboard(user2)

"""
# Real Used in:
1. Django
2. Flask
3. Banking Apps
4. Admin panels
"""
print('-------------------------------------------------------------------------------------------------')

"""
2. Logging Function Calls
Scenario: Track which function is called.
"""

def logger(func):
    def wrapper():
        print(f"{func.__name__} function started.")
        func()
        print(f"{func.__name__} function ended.")

    return wrapper

@logger
def payment():
    print("Processing Payment")

payment()

"""
# Real Used in:
1. Payment systems
2. APIs
3. Error tracking
4. Server monitoring
"""
print('-------------------------------------------------------------------------------------------------')

"""
3. Execution Time Measurement
Scenario: Check how much time a function takes.
"""

import time
def timer(func):
    def wrapper():
        start_time = time.time()
        func()
        end_time = time.time()
        print("Execution Time: ", end_time - start_time)
    return wrapper

@timer
def task():
    time.sleep(2)
    print("Task completed")

task()

"""
# Real Used in:
1. Performance optimization
2. API response checking
3. Database query analysis
4. Machine Learning trainging
"""
print('-------------------------------------------------------------------------------------------------')

"""
4. Role-Based Access
Scenario: Only admin can delete users.
"""

def admin_only(func):
    def wrapper(user):
        if user["role"] == "admin":
            return func(user)
        else:
            print("Access Denied")
    return wrapper

@admin_only
def delete_user(user):
    print("User Deleted")

admin = {"role": "admin"}
student = {"role": "student"}

delete_user(admin)
delete_user(student)

print('-------------------------------------------------------------------------------------------------')

"""
5. API Rate Limiting
Scenario: Limit API usage
"""

def limit_calls(func):
    count = 0
    def wrapper():
        nonlocal count

        if count < 3:
            count += 1
            return func()
        else:
            print("API limit exceeded")

    return wrapper

@limit_calls
def api():
    print("API called")

api()
api()
api()
api()

print('-------------------------------------------------------------------------------------------------')

"""
6. Retry Failed API Calls
Scenario: If API fail, retry automatically
"""

def retry(func):
    def wrapper():
        for i in range(3):
            try:
                return func()
            except:
                print("Retrying...")

    return wrapper

@retry
def api_call():
    raise Exception("Server Error")

api_call()

"""
# Real Used in:
1. Payment gateways
2. Cloud services
3. Network requests
4. Microservices 
"""
print('-------------------------------------------------------------------------------------------------')