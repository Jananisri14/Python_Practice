while True:
    print("Menu:")
    print("LIST OF OPTIONS")
    print("1.Append an Element")
    print("2.Insert an Element")
    print("3.Append a list to the given list")
    print("4.Modify an existing element")
    print("5.Delete an existing element from its position")
    print("6.Delete an existing element with a given value")
    print("7.Sort the list in ascending order")
    print("8.Sort the list in descending order")
    print("9.Display the list")
    print("10.Exit")
    choice=int(input("Enter your choice:"))
    list=[10,20,30,40,50]
    if choice==1:
        ele=int(input("Enter the elements:"))
        list.append(ele)
        print(list)
    elif choice==2:
        list.insert(2,25)
        print(list)
    elif choice==3:
        list2=[60,70]
        list.extend(list2)
        print(list)
    elif choice==4:
        list.insert(5,55)
        print(list)
    elif choice==5:
        list.pop(3)
        print(list)
    elif choice==6:
        list.remove(50)
        print(list)
    elif choice==7:
        list.sort()
        print(list)
    elif choice==8:
        list.sort(reverse=True)
        print(list)
    elif choice==9:
        print(list)
    elif choice==10:
        break
    else:
        print("Invalid Number")




