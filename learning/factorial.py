n=int(input("enter your number"))
def cal_fact(n):
 f=1
 for i in range(1,n+1):
    f*=i
 print(f)

cal_fact(n)