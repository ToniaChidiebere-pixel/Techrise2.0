import calendar

# Year=int(input("Year: "))
# Month=input("Month(number or name): ").strip().lower()

# Months=["january", "february", "march", "april", "may", "june",
#         "july","august", "september", "october", "november", "december"] # assigning numbers to the months for easy input
# if Month.isdigit():
#     month_name=int(Month)
# else:
#     month_name = Months.index(Month)+1

# print(calendar.month(Year,month_name))#To get the first day of the week and the total number of days in a mont
    

#QUESTION 2

# Year=int(input("Year: ")) #initialize an input
# Month=input("Enter Month: ").strip().lower()  #remove space and change to lower cases
# End_Month=input("Enter End Month: ").strip().lower()  #remove space and change to lower case

# Months=["january", "february", "march", "april", "may", "june",
#          "july","august", "september", "october", "november", "december"]  #declare  a month list

# if Month.isdigit():  #if month is a digit, declare a variable for it
#     Month1=int(Month)
# else:
#     Month1= Months.index(Month)+1 # assign the months to their index
# if End_Month.isdigit():
#     Month2=int(End_Month)
# else:
#     Month2=Months.index(End_Month)+1
# for i in range(Month1,Month2+1):  #using a for loop find the range of the months from start month to end month
#     print(calendar.month(Year,i))



# QUESTION 3
# Nins=["12345678901","09876543210","24681012141","13579111315","67584930216","12345678901","09876543210","01928374651"]
# # create a list to store only unique Nins
# Unique_nins=[]
# for nin in Nins: # do a for loop and append nins that are not in unique nin to unique nin
#     if nin not in Unique_nins:
#         Unique_nins.append(nin)
#     else:
#         print(f"NIN {nin} already used! Duplicate removed.") 
# print(f"Lottery participant NINs: {Unique_nins}")

#CORRECTION 3
# # An easier way
# Nins=["12345678901","09876543210","24681012141","13579111315","67584930216","12345678901","09876543210","01928374651"]
# My_set=set(Nins)
# print(f"NINs:{My_set}")


#QUESTION 4a
#The Fibonacci sequence is a series of numbers where each number is the sum of the two before it.
#Formula= F(n)=F(n-1)+F(n-2) for n>=2

# def fibonacci(n):
#     a,b=0,1
#     for i in range(n):
#         print(a,end=" ")
#         a,b=b,a+b
# n = int(input("Enter how many Fibonacci numbers to print: "))
# fibonacci(n)


#QUESTION 4b
# a, b = 0, 1
# while b <= 100:
#     a, b = b, a + b
# print(f"The Fibonacci number before exceeding 100 is: {a}")

# #QUESTION 5
#Input the number
# n=int(input("Enter a number to find its factorial: "))
# #Initialize factorial
# factorial=1
# # calculate factorial using a loop
# for i in range(1,n+1):
#     factorial*=i
# print(f"The factorial of {n} is: {factorial}")

#OR
def fact(n):
    if n <0:
        return f'Undefined Result!'
    elif n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
x=5
result=fact(x)
print(result)