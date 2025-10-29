# # Retirement age calculator
# Worker_age=input("Enter workers age: ").strip()
# if Worker_age.isdigit():
#     age=int(Worker_age)+35
#     print(age)
# else:
#     print("Wrong input! write age in figures")


#General structure for exceptions:Using one try and except
#Finally is the last command it will obey
# try:
#     value=int(input("Enter a number: "))
#     result=100/value
#     print(result)
# except ValueError:
#     print("You must enter a valid number.")
# except ZeroDivisionError:
#     print("You cannot divide by Zero.")
# finally:
#     print("😁")

#finally is executed when there is error or not
# else is executed only where there is no error

# try:
#     Worker_age=input("Enter workers age: ").strip()
#     if not Worker_age.isdigit():
#         raise ValueError ("Enter age in figure")
#     age=int(Worker_age)
#     if not age >=18 and age <=25:
#         raise ValueError ("Worker's age must be between 18 and 25")
# except ValueError as e:
#     print(f"Enter correct information: {e}")
# else:
#     retirement_age=age+35
#     print(f"You will retire at {retirement_age} years old.")
# finally:
#     print(" You are good😁")


# Open user form
# try:
#     User_data=open("data.txt","r")
#     content = User_data.read()
# except FileNotFoundError:
#     print("File not found.")
# finally:
#     print("Closing file...")

# EVEN NUMBERS COLLECTION
# Even_numbers=[]
# while True:
#     try:
#         Number=input("Enter a number: ").strip() # initialize a number variable
#         if not Number.isdigit(): # if number is not a digit number, raise an error
#             raise ValueError ("Enter number in figure")
#         Numbers=int(Number)
#         if Numbers < 2:   # if number is less than 2, raise an error
#             raise ValueError ("Enter a number >= 2")
#     except ValueError as n:
#         print(f"Enter correct number {n}")
#         break
#     else:
#         if Numbers %2==0: # if number is even append to the empty list
#             print(f"{Numbers} is an even number")
#             Even_numbers.append(Numbers)
#             print(f"Even numbers are: {Even_numbers}")
#         else:
#             print("The number is odd") 
#     finally:
#         print("I am happy")

class ZeroError(Exception):
    '''This is the error raised if the number is Zero'''
    pass
Even_numbers=[]
while True:
    try:
        Number=input("Enter a number: ").strip() # initialize a number variable
        if not Number.isdigit(): # if number is not a digit number, raise an error
            raise ValueError ("Enter number in figure")
        Numbers=int(Number) 
        if Numbers==0:  # if number is equal to Zero, raise an error
            raise ZeroError ("Enter number greater than 0")
        if Numbers < 2:   # if number is less than 2, raise an error
            raise ValueError ("Enter a number >= 2")
    except ValueError as n:
        print(f"Enter correct number {n}")
    except ZeroError as Z:
        print(f"Enter number greater than 0")
        break
    else:
        if Numbers %2==0: # if number is even append to the empty list
            print(f"{Numbers} is an even number")
            Even_numbers.append(Numbers)
            print(f"Even numbers are: {Even_numbers}")
        else:
            print("The number is odd") 
    finally:
        print("I am happy")


    
