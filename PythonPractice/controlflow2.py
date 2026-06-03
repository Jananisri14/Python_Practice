#Question 3
num1=int(input("Enter a Number:"))
if num1>0:
    print("Positive")
elif num1<0:
    print("Negative")
else:
    print("Zero")
#Question 4
age=int(input("Enter a Age:"))
if age>=4:
    print("Eligible")
else:
    print("Not Eligible")
#Question 5
price=int(input("Enter a Price:"))
if price<=15000:
    print("Mobile chosen is within the budget")
if price>15000:
    print("Mobile chosen is beyond the budget") 
#Question 6
age2=int(input("Enter a Age:"))
if age2<13 and age2>0:
    print("Cartoon Club")
elif age2>12 and age2<20:
    print("Teens Club")
elif age2<0:
    print("Invalid Age")
else:
    print("Not Allowed")
