
def prime_factors(n):
    factor=[]

    while n%2==0:
        factor.append(2)
        n//=2

    i=3
    while i*i<=n:
        while n%i==0:
            factor.append(i)
            n//=i
        i+=2

    if n>1:
        factor.append(n)

    return factor


n=int(input("Enter a number"))
print("Prime factors:",prime_factors(n))