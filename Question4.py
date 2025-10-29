Numbers=[1,2,3,4,5,6,7,8,9,10]
even=list(filter(lambda x:x%2==0, Numbers))
squared=list(map(lambda x:x**2,Numbers))
greater_than=list(filter(lambda x:x>50,squared))
print(f"Even numbers:{even}")
print(f"Squared:{squared}")
print(f"Greater than 50:{greater_than}")