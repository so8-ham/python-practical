n=int(input("Enter a number"))
a,b=0,1
if n<=0:
    print("Please enter a positive number")
elif n==1:
    print(a)
else:
    print("Fibbonacci series:")
    for i in range(n):
        print(a,end=" ")
        a,b=b,a+b