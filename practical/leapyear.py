num=int(input("Enter a Number"))

if(num%4==0 and num%100!=0)or(num%400==0):
    print("leap Year")
else:
    print("Not a Leap Year")