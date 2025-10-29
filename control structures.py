# #SEQUENTIALCONTROL
# y=10
# x=5
# z=y+x
# print(z)

#CONDITIONAL CONTROL
"""CONTROL STRUCTURES FOR CONDITIONAL STATEMENT
keyword,condition:
    instructions to be executed
# """
# x=15
# y=3
# if y<=2:
#     print(x+y)
# else:
# #     print(x*y)

# int1=int(input("Please enter the number: "))
# if int1>=10  and int1<=20: #try this with a logical operator
#     print("you have won a car")
# # elif 40>=int1<=50:
#     print("you have won a van")
# else:
#     print("try again next time")

#ITERATION CONTROL
"""
- Iteration means repeating a set of instruction mutiple times until a condition is met
FOR: when the number of iteration is known and are definite
WHILE: when the number of iteration is not known and it's indefinite until a condition is met
 """
# x=range(5)
# for num in x:
#     print(num)

# fruits=["apple","banana","cherry","mango","pear"]
# for fruit in fruits:
#     print(f"I like {fruit}\n") # f formating uses a curly bracket, if not it will just print -i like fruit
# the n is for new line, you can decide to leave it

# x=5728725 #int objecct is not iterable
# for num in x:
#     print(num)

# total=0
# number=1
# while total <=50:
#     total+=number
#     print(f"Added{number},total is now {total}")
#     number+=1
# print(f"Final total:{total}")

# # A simple menu that runs until user quits
# choice=""
# while choice != "q":
#     print("\n--Menu--")
#     print('1. Say Hello')
#     print('2. Say Goodbye')
#     print("q.Quit")

#     choice=input("Enter your choice: ")
#     if choice=="1":
#         print("Hello,User!")
#     elif choice =="2":
#         print("Goodbye,User!")
#     elif choice =="q":
#         print("Existing program...")
#     else:
#         print("Invalid choice!")

#Search and stop when found

# numbers=[10,25,30,45,50,60]
# target=45
# for num in numbers:
#     if num==45:
#         print(f"found {num}!")
#         break
#     print(f"checking {num}...")
        


# dict1={"name":"Adam","age":12,"class":"Junior","score":[60,78,90,100]}
# for n in dict1: #if you use a default loop, you will get the keys alone
#     print(n)
# # if you want to look over a list in dict use dot.
# for n in dict1.values():
#     print(n)


# multiplication=range(1,13)
# for rg in multiplication: #row (1-12)
#     for rgs in multiplication: #column (1-12)
#         product = rg*rgs #product
#         print(f"{rgs}x{rg} ={product:<6}", end= " ") 
#     print()

# x=range(1,13)
# for item in x:
#     for item2 in x:
#         print(f"{item}x{item2} = {(item*item2):<4}",end="\t") #\n and \t are two diff things


# row=5
# for i in range(row):
#     for j in range(i):
#         print("*", end=" ")  #if you don't add this end, it will be disorganized,it won't come out in one line each
#     print()

# count=0
# while count <=5:
#     print("God is good") 
#     count += 1  # in while loop, you need to do an update unlike for loop

# password= "Tonia123"
# attempt=0
# max_attempt=3
# while attempt<max_attempt:
#   password_checker=(input("Enter password: ")) 
#   attempt +=1
#   remaining_attempt=max_attempt-attempt
#   if password==password_checker:
#     print("Login successful!")
#     break
#   if password != password_checker:
#        print(f"Incorrect password, you have {max_attempt-attempt} attempts left!")
# else:
#       print("Try again later!")
   
#DIFF BTW is and ==
# is - checks if both variables point to the same object in memory
# == - checks if the values of both variables are equal

#BREAK STATEMENT
# fruits=["apple","banana","cherry"]
# for x in fruits:
#     print(x)
#     if x=="banana":
#         break

# #CONTINUE STATEMENT
# fruits=["apple","banana","cherry"]
# for x in fruits:
#     if x=="banana":
#       continue
#     print(x)
        
#print all numbers from 0 to 5, and print a message when the loop has ended:
# for x in range(6):
#     print(x)
# else:
#     print("Finally finished")

#BREAK
#CONTINUE
# list1=[]
# number=(1,8,-5,0,16,94,-35,72,-47,-29)
# for num in number:
#     if num <0:
#         print(num)
#         break

# list1 =[10,0,25,-5,30,15,0,45]
# list2=[]
# for x in list1:
#     if x >0:
#         list2.append(x)
#     elif x ==0:
#         #print("E no dey for here")
#         continue
#     elif x<0:
#        # print("We don jam bad error")
#         continue
# print(list2)

# # Skip even numbers
# for i in range(1,11):
#     if i %2==0:
#         continue #this continue means skip even numbers
#     print(i)

# def greet():
#     print("Hello,Data Engineer")
#     print("Welcome to Python Function!")
# greet()

# def multiply(x,y):
#     #return(x*y)
#     result =multiply(5,3)
#     print(result)

# def validate_age(age):
#     '''check if age is valiid'''
#     if age<0:
#         return "Error: Age can not be negative"
#     if age>120:
#         return "Error: Age seems unrealistic"
#     return "Age is valid"
# print(validate_age(-12))
# print(validate_age(130))
# print(validate_age(20))

# def calculate_total(*values):
#     '''sums any number of values'''
#     return sum(values)
# # can pass any number of arguments
# print(calculate_total(6))
# print(calculate_total(5,9))
# print(calculate_total(5,8,12))
# print(calculate_total(2,5,0,56,21,98))

