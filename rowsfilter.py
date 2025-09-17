import pandas as pd 

data = {
    "Name":['Ram', 'Shyam', 'Ghanshyam', 'Ravi', 'Sita', 'Gita', 'Ankit', 'Ashok'],
    "Age":[20, 21, 30, 25, 22, 28, 24, 23],
    "Salary":[20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000],
    "Performance score":[85, 90, 95, 80, 75, 88, 92, 89]
}
df = pd.DataFrame(data)
print("samaple DataFrame")
print(df)

high_salary = df[df['Salary'] > 50000]
print('Employees with Salary > 50000')
print(high_salary)

#filtered rows salary > 50000 and age < 25
filtered  = df[(df['Age'] > 25) & (df['Salary'] > 50000)]
print(f'Employee with Salary > 50000 + Age > 25')
print(filtered)

#using OR condition
filtered_or = df[(df['Age'] > 25)  | (df['Salary'] > 50000)]
print(f'Employee with Salary > 50000 or age > 25')
print(filtered_or)