salary = float(input("Enter your salary: "))

if salary < 30000:
    tax = salary * 0.05
elif salary <= 70000:
    tax = salary * 0.15
else:
    tax = salary * 0.25

final_salary = salary - tax

print("Salary:", salary)
print("Tax:", tax)
print("Final Salary after tax:", final_salary)
