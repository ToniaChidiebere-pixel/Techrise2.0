import math
def is_prime(number): #funtion to check if the number is prime
    if number<=1:
        return False  #numbers less than or equals to 1 are not prime
    divisor=2 
    while divisor<=math.sqrt(number):  # Check divisibility up to the square root of the number
        if number % divisor ==0:
            return False
        divisor+=1
    return True   # If no divisors found, it's prime

def find_primes(start,end):  # Function to find all primes between 'start' and 'end'
    primes=[]
    for num in range(start,end +1):  # check numbers from start to end
        if is_prime(num):
            primes.append(num)
    return primes
print(find_primes(1,20))
