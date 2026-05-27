def words(val1):
     digit_words = {'0': 'zero','1': 'one','2': 'two','3': 'three', '4': 'four','5': 'five','6': 'six','7': 'seven','8': 'eight','9': 'nine'}
     result = []
     for digit in val1:
        if digit in digit_words:
            result.append(digit_words[digit])
     print(result)


num = input("Enter number: ")
words(num)