def odd_sum(lb, ub):
    total = 0
    for i in range(lb, ub + 1):
        if i % 2 != 0:
            total += i
    return total
def even_sum(lb, ub):
    total = 0
    for i in range(lb, ub + 1):
        if i % 2 == 0:
            total += i
    return total

lower = int(input())
upper = int(input())

odd = odd_sum(lower, upper)
even = even_sum(lower, upper)

print("The sum of odd numbers is:", odd)
print("The sum of even numbers is:", even)
print("The absolute difference is:", abs(odd - even))