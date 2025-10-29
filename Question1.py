def celsius_to_fahrenheit(celsius): # define a function
    F=(celsius*9/5)+32 #write the formula for conversion
    C=(F-32)*5/9
    return F  #call back your F
print(celsius_to_fahrenheit(0)) 

def fahrenheit_to_celsius(fahrenheit):
    C=(fahrenheit-32)*5/9
    F=(C*9/5)+32
    return C
print(fahrenheit_to_celsius(98.6))
