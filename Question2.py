import statistics
numbers=[10,20,30,40,50]
def calculate_mean(numbers):
    '''calculate the mean of a list of numbers'''
    return statistics.mean(numbers)

def calculate_median(numbers):
    '''calculate the median of a list of numbers'''
    return statistics.median(numbers)

def calculate_range(numbers):
    '''calculate the range of a list of numbers'''
    x =max(numbers)
    y = min(numbers)
    z = x-y
    return z

def calculate_sum(numbers):
    '''calculate the sum of a list of numbers'''
    return sum(numbers)
print(f"Mean={calculate_mean(numbers)}")
print(f"Median={calculate_median(numbers)}")
print(f"Range={calculate_range(numbers)}")
print(f"Sum={calculate_sum(numbers)}")