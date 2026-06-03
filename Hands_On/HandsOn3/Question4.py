def increment_salary(salary, rating):
    if salary <= 0 or rating < 1 or rating > 10:
        return "Invalid Input"

    if rating >= 1 and rating <= 4:
        increment = salary * 0.10

    elif rating <= 7:
        increment = salary * 0.25

    else:
        increment = salary * 0.30
        return salary + increment
salary = float(input("Enter the salary: "))
rating = float(input("Enter the appraisal rating: "))
print(increment_salary(salary, rating))