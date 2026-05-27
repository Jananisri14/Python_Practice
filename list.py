t=list()
print(t)
vowels="aeiou"
t2=list(vowels)
print(t2)
#Deletion
list=[10,20,30,40,50]
del list[3]
print(list)
list2=["red","green","white","black"]
for i in range(len(list2)):
    print(list2[i])
#Sorting
list3=[7,6,8,3,2,4,6,1]#Ascending Order
list3.sort()
print(list3)
list4=[12,11,14,16,18,15]#Descending Order
list4.sort(reverse=True)
print(list4)
t3=list3.copy()
print(t3)