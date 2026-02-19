username=input("Enter username")
password=input("Enter password")

if username=="admin" and password=="pass":
    print("successful")
else:
    if(username!="admin"):
        print("wrong username")
    else:
        print("Wrong password")