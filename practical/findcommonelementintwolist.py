l1=[1,2,3,4,5,6,7,8,9]
l2=[2,4,6,8,10,12,14,16,18]
common_element=[]
for i in  range(len(l1)):
    for j in range(len(l2)):
        if(l1[i]==l2[j]):
            common_element.append(l1[i])
print("Common elements are:",common_element)
