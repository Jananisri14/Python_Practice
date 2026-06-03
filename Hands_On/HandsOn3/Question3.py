def new_salary(old_salary, hike):
    return old_salary + (old_salary * hike / 100)
salary = float(input("Enter salary: "))
hike = float(input("Enter hike percentage: "))
print("New Salary:", new_salary(salary, hike))