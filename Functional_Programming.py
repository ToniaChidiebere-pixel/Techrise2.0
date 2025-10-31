# Built in function e.g len,print,range
# The keyword to create a function is 'def'
# def greet():
#     return greet
# print("Hello")
# greet()

# a=5
# b=6
# def multi(n,m):     #Takes two numbers n and m
#     '''This is for multiplication'''  # A docs string is for documentation
#     print(n*m)
# multi()

# # A function is a reusable block of code
# def names(name):
#     print(name)

# def fruits(fruit1,fruit2):
#     print(f"I like {fruit1}.But i love {fruit2}")
# fruits("Banana","Cherry")
# x=fruits("Banana","Cherry")
# print(f"the fruit I love is in {x}")

# def add(n,m):
#     return n+m
# y=add(6,2)
# print(y)

# price=5000  # its not part of the code, its just an example
# def discount(price,percentage):
#     d= price*(percentage/100)
#     selling_price = price - d
#     return selling_price
# y=discount(3000,20)
# print(f"Discounted price is {y}")
# print(d) # Here d is not defined cos it's a local function
# print(price) # Here price is a global variable


# def unknown(*args) # Here *args tells python that the number of argument is unknown(it can be *anything)
# def add(*numbers):
#     Total=sum(numbers)
#     return Total
# y=(10,20,30)
# print(y)

# def user_profile(**details): # ** is for a key and value pair
#     profile={} # This empty dict is to create where we will put key,value details
#     for key,value in details.items():
#         profile[key]=value
#     return profile
# user=user_profile(name="John",age=28,sex="female",tribe="Igbo")
# print(user)


# # We declare variables in two ways: Local and Global variable
# # Local variables are declared within the function and used inside the function
# # Global varaibles are declared outside the function and used inside the function

# # To print in a horizontal line use "end="""

# for i in range(4):
#     for j in range(4):
#         print("#",end=' ')
#     print()   # this print() is for it to go to a new line

# def get_age(Name):
#     '''this functions gets your age'''
#     user_age=input("How old are you? ") #gets users age
#     return f'{Name}, you are {user_age} old.'
# #print(get_age("Chima"))

