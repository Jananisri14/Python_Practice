my_set={1,2,3,4,3,2}
print(my_set)
my_set2=set([1,2,3,2])
print(my_set2)
my_set3={1,2,(3,4)}
print(my_set3)
# my_set4={1,2,[3,4]}
# print(my_set4)
my_set.add(6)
my_set.update([7,8,9])
print(my_set)
my_set.discard(6)
print(my_set)
my_set.discard(10)
print(my_set)
#it throws an error if element is not present 
# my_set.remove(10)
# print(my_set)
my_set.pop()
my_set.pop()
print(my_set)
my_set.clear()
print(my_set)