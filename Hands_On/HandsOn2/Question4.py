sentence = input()
words = sentence.split()
for word in words:
    has_letter = False
    has_digit = False
    for ch in word:
        if ch.isalpha():
            has_letter = True
        elif ch.isdigit():
            has_digit = True
    if has_letter and has_digit:
        print(word)