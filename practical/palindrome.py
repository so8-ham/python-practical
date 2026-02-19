n=int(input("Enter a Number"))
n1=n
rev=0
while n1>0:
    digit=n1%10
    rev=rev*10+digit
    n1//=10

if(rev==n):
    print("Palindrome")
else:
    print("Not palindrome")