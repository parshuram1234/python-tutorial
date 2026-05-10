# Python Functions
"""
Python functions are reusable blocks of code used to perform a specific task.
They help organize programs into smaller sections and execute the same logic whenever needed by calling the function.
"""

"""
# Why Use Function
1. Code Reusability
2. Code Readability
3. Code Modularity
4. Code Maintainability
"""

"""
# Defining a Function
def function_name(parameters):
    # statement        #Body of Statement
    return expression  #Function return

"""


# Example: In this example, function checks whether the number passed as an argument is even or odd.
def evenOdd(x):
    if (x % 2 == 0):
        return "Even"
    else:
        return "False"

print(evenOdd(16))
print(evenOdd(7))

"""
# Types of Function Arguments
1. Default argument:
Default argument use a predefined value when no value is passed during the function call.
Example:
"""
def myFun(x, y=20):
    print('X:', x)
    print('Y:', y)

myFun(10)

"""
2. Keyword Arguments: 
pass values using parameter name, so argument order does not matter.

Example:
"""
def student(fname, lname):
    print(fname, lname)

student(fname='Parshuram', lname='Dhebe')
student(lname='Dhebe', fname='Parshuram')

"""
3. Positional Arguments:
values are assigned to parameters based on their order in the function call.

Example:
"""
def nameAge(name, age):
    print('Hi, I am', name)
    print('My age is', age)

print("Case -1:")
nameAge('Parshuram', 27)

print("Case - 2:")
nameAge(27, 'Parshuram')

"""
4. Arbitrary Arguments:
allow functions to accept multiple values. This is done using two special symbols:

1. *args: collects extra positional arguments as a tuple
2. **kwargs: collects extra keyword argumenta as a dictionary.

Example:
"""
def myFun(*args, **kwargs):
    print("Non-Keyword Arguments (*args):")
    for arg in args:
        print(arg)

    print("Keyword Arguments (**kwargs):")
    for key, value in kwargs.items():
        print(f"{key} == {value}")

myFun('Hey', 'Parshuram', first='Parshuram', mid='Babaram', last='Dhebe')

"""
Function within Functions:
A function defined inside another function is called an inner function (or nested function). 
It is used to organize related logic and access variable from the outer function.

Example:
"""
def f1():
    s = 'I Love Python'
    def f2():
        print(s)

    f2()

f1()

"""
Return Statement:
Return is used to end a function and send a value back to the called.
It can return any data type, multiple values (packed into a tuple),
Or None if no value is give.

Example:
"""
def sq_value(num):
    return num**2

print(sq_value(2))

"""
Pass by Reference and Pass by Value:
Variables refer to objects. Function behavior depends on whether the object is mutable or immutable.

1. Mutable objects like lists can be modified inside functions.
2. Immutable objects like integers and strings remain unchanged.

Example:
"""
def myFun(x):
    x[0] = 20

b = [10, 11, 12, 13]
myFun(b)
print(b)

def myFun1(x):
    x = 20

a = 10
myFun1(a)
print(a)