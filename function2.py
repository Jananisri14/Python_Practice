def circle(radius):
    print("Area of circle:",3.14*radius*radius)
def rectangle(len,breadth):
     print("Area of Rectangle:",len*breadth)
def square(side):
      print("Area of square:",side*4)
while True:
     print("Menu")
     print("1.Area of Circle")
     print("2.Area of Rectangle")
     print("3.Area of Square")
     print("4.Exit")
     choice=int(input("Enter the choice:"))
     if choice==1:
          rad=int(input("Enter the radius:"))
          circle(rad)
          
     elif choice==2:
          length=int(input("Enter the length:"))
          breadt=int(input("Enter the breadth:"))
          rectangle(length,breadt)
       
     elif choice==3:
          side=int(input("Enter the side:"))
          square(side)
         
     elif choice==4:
          break
     else:
          print("Wrong choice")
    
     

