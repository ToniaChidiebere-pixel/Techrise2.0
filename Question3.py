def validate_password(password): #define a function
    if len(password)<8: # it lenght has to be 8 characters long
        return False
    has_upper= any(i.isupper()for i in password) # check if it has uppercase letter
    has_lower=any(i.islower()for i in password)  # check if it has lowercase letter
    has_digit=any(i.isdigit()for i in password)  # if it contains a digit
    return has_upper and has_lower and has_digit
print(validate_password("Hello123"))
print(validate_password("hello"))


