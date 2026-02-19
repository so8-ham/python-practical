list=[1,4,3,2,1,4,6,5,6,5,3,4,2]
duplicate_element=[]
for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i]==list[j] and list[i] not in duplicate_element:
            duplicate_element.append(list[i])
print("Duplicate elements are:",duplicate_element)