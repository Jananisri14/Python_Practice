tuple1=(1,2.4,"ram",[1,2,3])
tuple2=1,2.4,"ram"
print(type(tuple1[3]))
print(type(tuple2))
t=(10,20,30,40,50)
t=(100,)+t[1:]
print(t)
address="monty@python.org"
uname,lname=address.split("@")
print(uname)
print(lname)
quotient,remainder=divmod(7,3)
print(quotient)
print(remainder)
dict1={}
dict2={1:"Apple",2:"orange"}
dict3={1:"CSE",'name':"sam",'list':[1,2,3],'tuple':(1,2,3)}
print(type(dict1))
print(type(dict2))
print(type(dict3))
print(dict())
num1=dict(x=5,y=0)
print(num1)
num2=dict({'x':4,'y':5})
print(num2)
num3=dict([('x',4),('y',5)])
print(num3)
Myfam={"child1":{"name":"ram","age":11},"child2":{"name":"ramya","age":14}}
print(Myfam)
print(Myfam["child2"])
print(Myfam["child1"]["name"])
thisdict={"brand":"ford","model":"mustag"}
# del thisdict["model"]
# print(thisdict)
# for x in thisdict:
#     print(x,thisdict[x])
print(thisdict.keys())
print(thisdict.values())
print(thisdict.items())
print(thisdict.pop("brand"))
d={1:"one",2:"three"}
d1={2:"two",3:"four"}
d.update(d1)
print(d)
squares={}
for x in range(5):
    squares[x]=x*x 
print(squares)
