def message(name,msg):
    print("Hello",name+" "+msg)
message(name="john",msg="Have a nice day")#2 keyword arguments
message(msg="Have a nice day",name="john")#2 keyword arguments(position order change)
message("john",msg="Have a nice day")#1 positional,1 keyword argument 
