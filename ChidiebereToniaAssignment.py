# QUESTION 1: Using the concept of a for loop, do a multiplication table from one to twelve i.e over the range of 1,13
#ANSWER:

multiplication=range(1,13)
for rg in multiplication: #row (1-12)
  for rgs in multiplication: #column (1-12)
    product = rg*rgs #product
    print(f"{rgs} x {rg}= {product}", end="\t")
  print()


# QUESTION 2: Using the concept of while loop, write the code for a password checker. The code will initialize a password and allow the user to input a password into the system, while the users password does not match the already initialized one after three attempt, the user will receiver a message to try again later but if the users password matches the initialized password before the maximum attempt is exhausted, the user receives a login successful message.
# ANSWER:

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
