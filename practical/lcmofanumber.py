import math
a=int(input("enter a number"))
b=int(input("enter a number"))

lcm=abs(a*b)//math.gcd(a,b)
print("LCM of",a,"and",b,"is",lcm)

