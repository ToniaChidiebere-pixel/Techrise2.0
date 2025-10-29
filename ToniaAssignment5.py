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

# Year=int(input("Year: "))
# Month=input("Enter Month: ").strip().lower()
# End_Month=input("Enter End Month: ").strip().lower()

# Months=["january", "february", "march", "april", "may", "june",
#          "july","august", "september", "october", "november", "december"]

# if Month.isdigit():
#     Month1=int(Month)
# else:
#     Month1= Months.index(Month)+1
# if End_Month.isdigit():
#     Month2=int(End_Month)
# else:
#     Month2=Months.index(End_Month)+1
# for i in range(Month1,Month2+1):
#     print(calendar.month(Year,i))

# QUESTION 3
# Nins=["12345678901","09876543210","24681012141","13579111315","67584930216","12345678901","09876543210","01928374651"]
# # create a list to store only unique Nins
# Unique_nins=[]
# for nin in Nins:
#     if nin not in Unique_nins:
#         Unique_nins.append(nin)
#     else:
#         print(f"NIN {nin} already used! Duplicate removed.")
# print(f"Lottery participant NINs: {Unique_nins}")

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
a, b = 0, 1
while b <= 100:
    a, b = b, a + b
print(f"The Fibonacci number before exceeding 100 is: {a}")

#QUESTION 5
#Input the number
n=int(input("Enter a number to find its factorial: "))
#Initialize factorial
factorial=1
# calculate factorial using a loop
for i in range(1,n+1):
    factorial*=1
print(f"The factorial of {n} is: {factorial}")