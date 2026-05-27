# 1.
# with open("text.txt", "r") as my_obj:
#     content = my_obj.read()
#     print(content)
# 2.
# my_obj=open("Myfiles.txt","w")
# my_obj.write("Heyy!! I have Started learning Python\n")
# my_obj.close()
# 3.
# my_obj=open("Myfiles.txt","w")
# my_obj.write("Heyy!! I have Started learning Python\n")
# my_obj.write(str(58)) # we i have to type cast otherwise it shows error 
# 4.
# my_obj=open("Myfiles2.txt","w")
# lines=("This is My First line\n","This is my Second line\n","This is my Third line\n")
# my_obj.writelines(lines)
# my_obj.close()
# 5.
# my_obj=open("Myfiles.txt","r")
# var=my_obj.read(10) #it takes only 10 characters or bytes
# print(var)
# 6.
# my_obj=open("Myfiles.txt","r")
# var=my_obj.read() #it takes all the data in the file 
# print(var)
# 7.
# my_obj=open("Myfiles.txt","r")
# var=my_obj.readline()
# print(var)
# 8.
# my_obj=open("Myfiles2.txt","r")
# var=my_obj.readlines()
# print(var)
# 9.
# my_obj=open("Myfiles2.txt","r")
# var=my_obj.readlines()
# for i in var:
#     words=i.split()
#     print(words)
# 10.
# my_obj=open("Myfiles2.txt","r")
# var=my_obj.readlines()
# for i in var:
#     words=i.splitlines()
#     print(words)
# 11.
# my_object=open("Myfiles3.txt","w")
# sentence=input("Enter the Sentence:")
# my_object.write(sentence)
# my_object.close()
# my_object=open("Myfiles3.txt","r")
# for i in my_object:
#     var=my_object.read()
#     print(i)
# my_object.close()
# 12.Offset
my_obj=open("Myfiles.txt","w")
my_obj.write("Heyy!! I have Started learning Python\n")
print("How many bytes:",my_obj.tell())
a=my_obj.seek(5)
print("bytes:",a)
print("After the seek",my_obj.tell())


