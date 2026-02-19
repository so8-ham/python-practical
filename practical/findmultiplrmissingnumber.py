l=[2,3,4,2,4,1,5,4,3,2]
missing_number=[]
for i in range(1,6):
    for j in l:
        if i==j:
            break
        else:
            if j==l[-1]:
                missing_number.append(i)
print("Missing numbers are:",missing_number)
