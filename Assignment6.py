#QUESTION 1
'''Write a code the generate passwords. The code prompts you for the number of passwords to generate.
 It prompts you again for the number of characters for the passwords after which it proceeds to generate
the passwords with the required number of characters. The number of characters should be the same for each password'''

# import string
# import random

# Num_of_password=int(input("Enter the number of password to create:")) #input the number of password
# length=int(input("Enter the lenght of password:")) # input the lenght of the password

# #define possible characters, creates a collection of possible characters your password can use
# characters = string.ascii_letters + string.digits + string.punctuation

# print("\n Here is your password:")

# for i in range(Num_of_password): # use a for loop to loop through password
#     password =''.join(random.choice(characters) #do a random pick on the characters
#                      for _ in range(length)) # repeat the process length times
#     print(f"{i+1}:{password}")

#QUESTION 2
'''Write a code to get your current working directory'''
# from pathlib import Path  #This imports the Path class from Python’s built-in pathlib module.
# cwd = Path.cwd()
# # Path.cwd() is a class method that returns a Path object representing the current working directory (CWD)

# print("Current Working Directory:", cwd)

#QUESTION 3
'''Write a code to write/append to a CSV file. 
a. The code prompts you to enter the name of the csv file. If the file exists, the system gives a message: "File existing" .
 If the file does not exist, it gives the message: "File does not exist. Creating file", after which the file is created 
 with the following headers: "name", "age" and "gender"'''

import csv
import os
# prompt the user to enter the name of the csv file
Filename = input("Enter the name of the CSV file (with .csv extension): ")
#check if the file name exist
if os.path.exists(Filename):
    print("File existing")
else:
    print("File does not exist. creating file...")

# create a new csv file with header
    
'''open() → is a built-in Python function that opens a file.
file_name → is the name of the file the user entered (like "students.csv").
mode='w' → means “write mode”.
It creates a new file if it doesn’t exist.
If it already exists, it overwrites (deletes everything and starts fresh).
newline='' → prevents blank lines from being added between rows when writing CSV files on Windows.
as file: → assigns the opened file to a variable called file, which we can use inside the block.'''
with open(Filename,mode="w", newline="") as file:
    writer = csv.writer(file)  # create a writer object for writing rows into the csv file
    writer.writerow(["name", "age", "gender"]) #writes the header row onces when the file is first created
print(f"File '{Filename}' created successfully with headers: name, age, gender.")

# QUESTION 3B
'''The system them prompts you to enter your name, age, and gender
(there should be three prompts, one for each of the headings).'''

Name=input("Enter Your Name: ")
Age=input("Enter Your Age: ")
Gender=input("Enter Your Gender: ")

# QUESTION 3C
'''The system proceeds to write the information provided to the csv file.''' 

with open(Filename,mode="a", newline="") as file: #mode='a' means appending to the existing file
    writer=csv.writer(file)
    writer.writerow([Name,Age,Gender])
    
# QUESTION 3D
''' On completion the system gives a message: "Information successfully written to the CSV file'''

print("Information successfully written to the CSV file")

#QUESTION 4
'''Follow the instructions:
a. Create a folder on your desktop.

b. Add a minimum of 20 random images(.jpg format) to the 
folder.

c. Write a code to rename the images in the folder on your
desktop to read 'IMG01', IMG02', ....... to the last image'''

# import os   # Import the 'os' module, which allows us to work with files and folders

# # Ask the user to enter the full path of the folder that contains the images
# folder = input("Enter folder path: ")

# # Loop through the files in the folder one by one
# # 'os.listdir(folder)' lists all files and subfolders inside the folder
# # 'sorted(...)' arranges them alphabetically
# # 'enumerate(..., start=1)' gives each file a number starting from 1
# for i, file in enumerate(sorted(os.listdir(folder)), start=1):

#     # Convert the filename to lowercase using .lower()
#     # Then check if it ends with '.jpg' (so only JPG images are renamed)
#     if file.lower().endswith(".jpg"):

#         # Create a new name for the image, such as IMG01.jpg, IMG02.jpg, etc.
#         # f-string lets us insert 'i' inside the string
#         # ':02' means always show at least 2 digits (01, 02, 03, ...)
#         new_name = f"IMG{i:02}.jpg"

#         # Use os.path.join() to safely build the full path of the old and new file names
#         old_path = os.path.join(folder, file)       # The current full path of the image
#         new_path = os.path.join(folder, new_name)   # The new full path (renamed image)

#         # Rename the file from its old name to the new name
#         os.rename(old_path, new_path)

# # After the loop finishes, print this message to tell the user the task is done
# print("Done renaming all images!")

#QUESTION 5
'''Turn your code in question 4 to a GUI'''

# Import necessary modules
# import os                     # Used for file and folder operations (like renaming)
# import tkinter as tk           # Main library for building GUIs (Graphical User Interfaces)
# from tkinter import filedialog, messagebox  # Tools from tkinter: for folder selection and popup messages

# # Create the main tkinter window
# root = tk.Tk()                 # Initializes the GUI system (every tkinter app needs this)
# root.withdraw()                # Hides the main window, since we only want dialogs — not a blank GUI window

# # Ask the user to select a folder
# folder = filedialog.askdirectory(title="Select a folder with images")  
# # This opens a file explorer window for the user to pick a folder
# # The chosen folder path is stored in the variable folder

# # Check if the user selected a folder
# if folder:  
#     # Loop through all files in the folder, numbering them starting from 1
#     for i, file in enumerate(sorted(os.listdir(folder)), start=1):
#         # Check if the file name ends with ".jpg" (case-insensitive)
#         if file.lower().endswith(".jpg"):
#             # Create the new file name using the pattern IMG01, IMG02, etc.
#             new_name = f"IMG{i:02}.jpg"  # :02 ensures two digits (e.g., 01, 02, 03)
            
#             # Get the full paths (old and new) for renaming
#             old_path = os.path.join(folder, file)     # Combines folder path with current file name
#             new_path = os.path.join(folder, new_name) # Combines folder path with new file name

#             # Rename the file
#             os.rename(old_path, new_path)

#     # Show a success message when done
#     messagebox.showinfo("Success", "✅ All images renamed successfully!")

# else:
#     # If no folder was selected (user cancelled), show a warning message
#     messagebox.showwarning("Cancelled", "⚠ No folder selected.")
# 


#QUESTION 6
# ''' Turn your GUI in question5 to a standalone executable application
# '''
# install pyinstaller into your terminal(it converts python scripts into.exe files)
# save the question 5 code into a new file and add .py
# put the file name into your terminal and run


# QUESTION 7
''' Write a code to print all the prime numbers between 1 and N'''

'''A prime number is a number that is greater than one and is divisble by 1 and itself without any remainder'''

# # Ask the user to enter a number (N)
# N = int(input("Enter a number: "))

# #(1 is not a prime number)
# #Print a message to show the range
# print(f"Prime numbers between 1 and {N} are:")
# for num in range(2, N + 1):
#     # Assume the number is prime
#     is_prime = True

#     # Check if the number has any divisors
#     # We only check up to the square root of the number for efficiency
#     for i in range(2, int(num ** 0.5) + 1):
#         # If num is divisible by i, it is not a prime number
#         if num % i == 0:
#             is_prime = False
#             break  # Exit the inner loop early

#     # If no divisors were found, print the prime number
#     if is_prime:
#         print(num, end=' ')
