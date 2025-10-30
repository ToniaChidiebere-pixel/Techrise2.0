# list1= "*        *"
# list2= "**      **"
# list3= "***    ***"
# list4= "****  ****"
# list5= "**********"


# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list4)
# print(list3)
# print(list2)
# print(list1)

#QUESTION 2
# list1=("       *       ")
# list2=("      ***      ")
# list3=("     *****     ")
# list4=("    *******    ")
# list5=("   *********   ")
# list6=("  ***********  ")
# list7=(" ************* ")


# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list6)
# print(list7)
# print(list6)
# print(list5)
# print(list4)
# print(list3)
# print(list2)
# print(list1)


# #QUESTION 3
# list1=("      *          *      ")
# list2=("     ***        ***     ")
# list3=("    *****      *****    ")
# list4=("   *******    *******   ")
# list5=("  *********  *********  ")
# list6=(" ********************** ")

# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list6)

#QUESTION 4
# list1=("***********")
# list2=(" ********* ")
# list3=("  *******  ")
# list4=("   *****   ")
# list5=("    ***    ")
# list6=("     *     ")

# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list6)
# print(list5)
# print(list4)
# print(list3)
# print(list2)
# print(list1)

#QUESTION 5
# list1=("*")
# list2=("**")
# list3=("***")
# list4=("****")
# list5=("*****")
# list6=("******")
# list7=("*******")
# list8=("********")

# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list6)
# print(list7)
# print(list8)

#QUESTION 6
# list1=(" ********* ")
# list2=("  *******  ")
# list3=("   *****   ")
# list4=("    ***    ")
# list5=("     *     ")

# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)

#QUESTION 7
# list1=("     *")
# list2=("    **")
# list3=("   ***")
# list4=("  ****")
# list5=(" *****")
# list6=("******")

# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list6)
# print(list5)
# print(list4)
# print(list3)
# print(list2)
# print(list1)

#QUESTION 8
# list1=("*")
# list2=("**")
# list3=("***")
# list4=("****")
# list5=("*****")
# list6=("******")

# print(list1)
# print(list2)
# print(list3)
# print(list4)
# print(list5)
# print(list6)
# print(list5)
# print(list4)
# print(list3)
# print(list2)
# print(list1)

#CORRECTION
#QUESTION 1

# def left_triangle(n):
#     print("Left Triangle: ")
#     for i in range(n):
#         for j in range(i+1):
#             print("* ",end='')
#         print()
# left_triangle(6)

#QUESTION 2
# def inv_right_angle(n):
#     print("\nInverted Right Triangle:")
#     for i in range(n):
#         for j in range(n-i):
#             print('* ',end='')
#         print()
# inv_right_angle(6)

#QUESTION 3
# def right_aligned_triangle(n):
#     print("\nRight Aligned Triangle:")
#     for i in range(1,n+1):
#         for j in range(n-1):
#             print(" ",end="")
#         for k in range(i):
#             print("* ",end="")
#         print()
# right_aligned_triangle(6)

#QUESTION 4
def inverted_right_aligned_triangle(n):
    print("\nInverted Right Aligned Triangle")
    for i in range(n,0,-1):
        for j in range(n-1):
            print(" ",end="")
        for k in range(i):
            print("* ",end="")
        print()
inverted_right_aligned_triangle(6)