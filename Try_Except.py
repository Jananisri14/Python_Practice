# 1.---------------------
# try:
#     a=int(input("Enter the num1:"))
#     b=int(input("Enter the num2:"))
#     c=a/b
# except(ZeroDivisionError):
#     print("Cant divide it")
# print("Divides Successfully")
# 2.--------------------
# try:
#     a=int(input("Enter the num1:"))
#     b=int(input("Enter the num2:"))
#     c=a/b
# except(ZeroDivisionError):
#     print("Cant divide it")
# except NameError:
#     print("This is Value error")
# else:
#     print("I will execute when no exception occurs")
# finally:
#     print("It Always Executed")
# 3.-----------------
# try:
#     fh=open("text.txt","w")
#     try:
#         fh.write("Hii!! This is Janani Sri!")
#     finally:
#         print("Going to the file")
#         fh.close
# except IOError:
#     print("Error Occured No file Found")
# else:
#     print("No Error Occurred")
# finally:
#     print("It Always Executed")
# 4.--------------------
# try:
#     num=int(input("Enter the number:"))
#     if num<=0:
#         raise ValueError("This is a Negative Number")
# except ValueError as e:
#     print(e)
# print("Successfully handled")
# 5.----------------------
class Error(Exception):
    """Base Class For other Exception"""
    pass
class valueTooSmallerror(Error):
    """Raised When input value Is Too Small"""
    pass
class valueTooLargeerror(Error):
    """Raised When input value Is Too Large"""
    pass
num=int(input("Enter the Number 1:"))
while True:
    try:
        num2=int(input("Enter the Number 2:"))
        if num2<num:
            raise valueTooSmallerror
        elif num2>num:
            raise valueTooLargeerror
        break
    except valueTooSmallerror:
        print("valueTooSmallerror occurred")
    except valueTooLargeerror:
        print("valueTooLargeerror Occurred")
    finally:
        print("Always executed")
print("Successfully handled")    
   
