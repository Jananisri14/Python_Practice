string1 = input("Enter the original string: ")
string2 = input("Enter the new string: ")
updated_string = string1[:2] + string2 + string1[3:]
print("Updated string:", updated_string)