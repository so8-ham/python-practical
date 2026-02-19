n=int(input("Enter a number"))
sum=0
count=0
temp=n
while(temp>0):
    digit=temp%10
    count+=1
    temp//=10
temp=n
while(temp>0):
    digit=temp%10
    sum+=digit**count
    temp//=10
if(sum==n):
    print(n,"is an armstrong number")
else:
    print(n,"is not an armstrong number")
    
    