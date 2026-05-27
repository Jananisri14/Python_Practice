# 1.storing list using append
# listA=[]
# n=int(input("Enter the total number:"))
# for i in range(0,n):
#     print("Enter a Element")
#     ele=int(input())
#     listA.append(ele)
# print(listA)
# 2.storing list using split
# listA=[]
# ele=input("Enter the numbers:").split(' ')
# print(ele)
# 3.ele2=list(map(int,input("Enter the numbers:").split()))
# print(ele2)
# 4.with list Comprehension
# ele=[x**2 for x in range(5)]
# print(ele)
# 5.
# def increment(list2):
#     for i in range(0,len(list2)):
#         list2[i]+=5
#     print("Reference of list2",id(list2))
#     print(list2)
# list1=[10,20,30,40,50]
# print("Reference of list1",id(list1))
# print(list1)
# increment(list1)
# 6.
def increment(list2):
    list2=[1,2,3,4,5]
    for i in range(0,len(list2)):
        list2[i]+=5
    print("Reference of list2",id(list2))
    print(list2)
list1=[10,20,30,40,50]
print("Reference before fn call:",id(list1))
print("The list before fn call:")
print(list1)
increment(list1)
print("Reference After fn call:",id(list1))
print("The list After fn call:")
print(list1)