import pandas as pd 

data = {
    "Name":['Ram', 'Shyam', 'Ghanshyam', 'Ravi', 'Sita', 'Gita', 'Ankit', 'Ashok'],
    "Age":[20, 21, 30, 25, 22, 28, 24, 23],
    "Salary":[20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000],
    "Performance score":[85, 90, 95, 80, 75, 88, 92, 89]
}
df = pd.DataFrame(data)
print(df)

# Adding a new column
# Square bracket df["new_column_name"] = some _Data
df["Bonus"] = df['Salary'] * 0.1
print(df)

# using insert method
# df.insert(loc, "Column_Name", some_data)
df.insert(0, "Employee ID", [10,20,30,40,50,60,70,80])
print(df)
