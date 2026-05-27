num1=10
print(type(num1))
num2=3.18
print(type(num2))
word="Janani"
print(type(word))
word2='reshma'
print(type(word2))
list1=[5,3.6,'New Delhi',"world"]
print(type(list1))
print(type(list1[0]))
tuple=(3,3.8,"Apple")#it cannot change once It created
print(type(tuple))
print(type(tuple[1]))
set={5,3.6,'New Delhi',"world"}#It does not allows the duplicates
print(type(set))
var=None
print(type(var))
dictionary={"Name":"John","Age":25,"Grade":"A"}
print(type(dictionary))
print(dictionary["Grade"])
x=(1==True)
y=(1==False)
a=True+5
b=False+10
print(x)
print(y)
print(a)
print(b)
num1=5 
print(type(num1) is int)
num2=5
print(num1 is num2)
print(num1 is not num2)
print(id(num1))
c=[1,2,3]
print(1 in c)
print(8 not in c)
num3=10
num4=20
tot=num3+num4
print(tot)
print(type(tot))
typeconversion=float(tot)
print(typeconversion)
print(type(typeconversion))
fname=input("Enter your name: ")
age=int(input("Enter your age: "))
print(fname)
print(type(age))
print("My name is",fname,"I am ",age)
print("Apple","Orange","Guava")
print("Apple","Orange","Guava",sep=",",end=".\n")