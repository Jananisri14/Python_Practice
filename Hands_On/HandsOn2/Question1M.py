tuple1 = eval(input())
tuple2 = eval(input())
result = ()
for i in range(len(tuple1)):
    result += (tuple1[i] + tuple2[i],)
print(result)