#QUESTION 1
A=[]
B=[]
while True:
    numA=int(input("Enter a number,A: "))
    A.append(numA)
    numB=int(input("Enter a number,B: "))
    B.append(numB)
    if numA>numB:
        print(f"A-B = {numA-numB}")
        break
    if numB>numA:
        print(f"B-A = {numB-numA}")
        break
    else:
        print("Both conditions are negative")
        
    
#QUESTION 2
Sentence=input("Write a sentence: ")
if " " in Sentence:
    print(Sentence.replace(" ",""))
    result= ""
    index= 0
    for word in Sentence:
        if word.isalpha():
            if index  % 2 == 0:
                result += word.upper()
            else:
                result += word.lower()
            index += 1
print(result)
    
#QUESTION 3
Name=input("write your name: ")
Gender=input("Man or Woman?: ") 
Age=int(input("Write your age: "))

if Age <18 or Age >50:
    print("You are not eligible")
elif Gender == "Man":
    if Age >=18 and Age<25:
        print("Customer care department")
    if Age >=31 and Age <45:
        print("Engineering Department")
    else:
        print("Security man")
elif Gender == "Woman":
    if Age >=18 and Age <31:
        print("Customer care")
    else:
        print("Admin Department")

