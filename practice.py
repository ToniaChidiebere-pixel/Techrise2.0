# print("HELLO WORLD!")
# print("2+2")
# if 5>2:
#     print("five is greater than two")
# x=5
# y="hello world"
# print(x)
# #im about to code in python
# print("python is fun"); print("how are you"); print("i'm good")
# print("HELLO WORLD!",  end="")
# print("Python is fun")
# print(3)
# print(14645)
# print(87)
# print(5+5)
# print(2*4)
# print("my name is tonia, i am", 35, "years old")
# print("my name is tonia, i am 35 years old")
# c = "My name is " 
# d = "Goodluck"
# print(c+d)
# x=str(3+3)
# y=int(3)
# z=float(3)
# print(x)
# i="john"
# j=5
# print(type(i))
# print(type(j))
# g=4
# print(g)


# #16/10/2025(friday) practice

# x1=10
# x2=6
# y=x1+x2

# y="school"
# print(y)
# x=[1,2,3,4,5]
# print(x)
# print(x[0])
# names=["Ada","Bade","Mane","Moses","Femi"]
# print(names[0:2])
# names[3]=("Timothy")
# print(names)
# fruits=("orange","mango","banana","cherry","watermelon")
# print(fruits[3]) # you use () and [] when you want to slice anything
# #RANGE
# r=range(5) 
# for i in r:
#     print(i)
# v= ["apple","banana","cherry"]
# for i in range(len(v)):
#     print("fruit is good for you.")

#DICTIONARY (dict)
# dict1= {"name":"Alice",'age':20,"weight":42.5,"subjects":["physics","math"]}
# print(dict1)
# print(dict1["name"])  # slicing 
# dict1["age"]=35     # it is mutable, it can be modified
# # print(dict1)
# print(type(x1))
# print(float(x1))


# # LEGAL VARIABLE NAMES
# myvar= "Tonia"
# my_var= "Tonia"
# _my_var="Tonia"
# var2="Tonia"
# MYVAR="Tonia"
# #ILLEGAL VARIABLE NAMES
# 1var="Tonia"
# my var="Tonia"
# my-var="Tonia"

# # Camel case and pascal case in python
# MyVariableName="Tonia" #Pascal case
# myVariableName="Tonia" #Camel case
# my_variable_name='Tonia' #Snake case

# #ASSIGNING MULTIPLE VALUE TO A VARIABLE IN ONE LINE
# x,y,z="orange","banana","pawpaw"
# print(x)
# print(y)
# print(z)
# a=b=c="orange"
# print(a,b,c)
# #UNPACK A COLLECTION
# fruit =["cherry","watermelon","apple"]
# d,e,f=fruit
# print(d)
# print(e)
# print(f)

# #global variables are variables that are created outside a function
# x="awesome"
# def dog():   # def is a python keyword used to define a function
#     print("python is " + x)
# dog()
# y="beautiful"
# def coke():
#     y="fantastic"
#     print("python is "+ y)
# coke()
# print("python is "+y)
# coke()
# # when you creat a variable inside a function, that varaible is local and can only be used inside that function
# print("hello world")
# coke()
# def school():
#     global f
#     f="Tovia"
# school()
# print("I am "+ f)

#PYTHON DATA TYPES
#Built in data types
#variables can store data of diff types-
#text type as str
#numeric types as int,float,complex
#sequence types as list, tuple, range
#mapping types as dict
#set types as set, frozenset
#boolean data types as bool
#binary types as bytes, bytearray, memoryview
# #none data types as none
# H = "Hello World"
# h = 5
# I = 5.5
# G = False
# j = 1j
# J = ["apple", "pear", "guava"]
# K = ("apple", "pear", "guava")
# k = range(6) 
# L = {"apple", "pear", "guava"}
# l = b"Hello"
# M = bytearray(5)
# m = memoryview(bytes(5))
# N = frozenset({"apple", "pear", "guava"})
# n = None
# print(type(k))
# print(type(J))
# coke()
# dog()
# x=35e10
# #data type conversion
# x=1 #int
# y=2.8 #float
# z=1j #complex
# #convert from int to float
# a=float(x)
# #convert from float to int
# b=int(y)
# #convert from int to complex
# c=complex(x)
# # you can not convert a complex data type to another data type
# print(a)
# print(b)
# print(c)


# #python string
# print("It's alright")  #code inside code
# print("He is called 'johnny'")
# y="time"
# print(y)

#multiline string
w="""gvhhgftgvfgvghvghbvgbhgbjhh
hbjnhnnjhnmjhnmjknmjhmjkmj
gvbhgjnhgjnhjbnhjb
fvhjnhghjnjknhjnjnjhnjmjknghhg"""

# name=("ade" +str(1))  # to add a string to a number
# print(name)
# y=3.82
# print(int(y))

# y=("ade" + "2")
# print(y)

# #20TH OCTOBER, 2025 PRACTICE
# print("hello world")
# str1={"name":"obi","age":25}
# print(type(str1))

# list1=["obi","ada",26,37,55,"grace",20,36]
# print(list1[2::2])

# money1=("dollar ")
# money2=("naira")
# print(money1 + money2)
# str1=("ada is a girl")
# print(str1[3:])

# y=[5]
# print(y)
# print(type(y))

# x=(5,)
# print(x)
# print(type(x))

# tup1=(2,3,5,7,9) # how to change a tuple 
# tup1=list(tup1)
# print(tup1)
# tup1[2]=35
# tup1=tuple(tup1)
# print(tup1)

# list1.append(5)
# print(list1)

# list1.pop(5)
# print(list1)

# list1.pop()
# print(list1)

# p=range(5)
# print(p)
# print(range(5))
# print(range(0,5))

# dict1= {"name":"Alice",'age':20,"weight":42.5,"subjects":["physics","math"]}
# print(dict1["name"])

# set1={2,3,3,5,7,5,9}
# print(set1)

# set2={"ada","grace","Ada","mike"}
# print(set2)

# print(ord("A")) # the index of A and a
# print(ord("a"))

# x=15
# y=4
# print(x-y)


#21IST OCTOBER,2025 BY EMMANUEL MEJEH

#CATEGORIES OF OPERATORS
"""-Arithematic operators
-Assignment operators
-Comparison operators
"""

# how to write a percentage 50% of 200
# print(50/100 * 200)

# # for every comparision operator the answer is usually a boolean
# list= [90,91,140,120,70,18]
# adult=[]
# for item in list:
#     if item <=100:
#         adult.append(item)
# print(adult)

# # #LOGICAL OPERATORS
# x=50//4
# y=5
# z=20/2
# a=10/1
# b=7
# if a>b and x<z:
#     print("this should be T")
# else:
#     print("this should be F")
# if a>b or x>z:
#     print("this should be T")

# print(3<5 and 5>1)
# print(5<7 and 7>10)
# print(3<5 or 5>10)
# print(3>5 or 7>20)

# #IDENTITY AND MEMBERSHIP OPERATORS
# fruits=["orange","banana","apple"]
# if "apple" in fruits:
#     print("true")
# else:
#     print("item is not a fruit")

# # how to change to upper case
# name =("alice")
# print(name.upper())
# print(name.capitalize())
# print(name.endswith("e"))

# name="alice olisa" # to split names
# first_name= name.split(" ")[0] # you can put 1 to print the second name
# print(first_name)
# print(name.replace("alice","emeka")) # to replace a name

# first_name=name.upper().split(" ")[0] # to join methods together
# print(first_name)

# x=[2,3,4,5,7,6,7,7,7,3,8,9]
# print(len(x))
# print(max(x))
# print(min(x))
# print(x.count(7))
# print(x.index(9))

# #LIST METHODS
# list=["apple","banana","avocado"]
# list.append("pineapple")
# print(list)
# list.insert(1,"orange")
# print(list)
# list.remove("banana")
# print(list)
# list.pop()
# print(list)

#CONTROL STRUCTURES
"""1. CONDITIONAL STATEMENT(if, elif,else)
2. LOOPS(for and while loops)"""

# x=10
# if x>0:
#     print("x is positive")
# elif x == 0:
#     print("x is zero")
# else:
#     print("x is negative")

# #LIST AND LOOPS
# list4=[1,2,3,4,5,6,7,8,9,10] #we use a loop whenever we want to go through this items one after the other
# for num in list4:
#     print(num)
#     print(num*2)
# for num in list4:
#     if num > 5:
#         print(num)

# x=range(50)
# print(list(range(0,50,2)))

# rg=range(50)
# even=[]
# for i in rg:
#     if i % 2==0 and i>0:
#         even.append(i)
# even.append(50)
# print(even)

HR=[150,160,110,90,100,120,91,94,96,153,200,270,20,16,112,115,125]
print(type(HR))

# new_born=[]
# Children=[]
# Adults=[]
# Outliers=[]

# for rate in HR:
#     if 125<=rate<=153:
#         new_born.append(rate)
#     elif 110<= rate <= 120:
#         Children.append(rate)
#     elif 90 <= rate <= 100:
#         Adults.append(rate)
#     else:
#         Outliers.append(rate)

# print("New Born Heart Rates:", new_born)
# print("Children Heart Rates:", Children)
# print("Adults Heart Rates:", Adults)
# print("Outliers Heart Rates:", Outliers)

# car={"brand":"Ford","model":"Mustang","year":1964} #DICT KEYS
# x=car.keys()
# print(x)
# car["color"]="white"
# print(x)

#23RD OCTOBER,2025  
# OPERATOR PRECEDENCE
# parenthesis has the highest precedence

# Email="student@example.com"   #SLICING
# #Extract username before@
# Username= Email[:Email.index("@")]
# print(Username)
# #Extract Domain
# Domain=Email[Email.index("@")+1:]
# print(Domain)

# #SEARCHING METHODS IN STRING
# sentence = "Learning Python is fun and Python is powerful"
# #Find position of substring
# print(sentence.find("Python"))
# #Count Ocurrence
# print(sentence.count("Python"))
# #Check if string ends/starts with a substring
# print(sentence.startswith("Learning"))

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