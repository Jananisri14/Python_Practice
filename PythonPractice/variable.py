#num=2 #if you need to change value,it is achieved by using global keyword
# def demo():
#     num=num*2
#     print("In function num=",num)
# demo()
num=2
def demo():
    global num
    num=num*2
    print("In function num=",num)
demo()