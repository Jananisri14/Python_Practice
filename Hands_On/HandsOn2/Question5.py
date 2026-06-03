str1 = input()
lowercase = ""
uppercase = ""
for ch in str1:
    if ch.islower():
        lowercase += ch
    else:
        uppercase += ch
print(lowercase + uppercase)