import pandas as pd 

data = {
    "Name":['Ram', 'Shyam', 'Ghanshyam', 'Ravi', 'Sita', 'Gita', 'Ankit', 'Ashok'],
    "Age":[20, 21, 30, 25, 22, 28, 24, 23],
    "Salary":[20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000],
    "Performance score":[85, 90, 95, 80, 75, 88, 92, 89]
}
df = pd.DataFrame(data)
print(df)

# df.drop(columns = ["ColumnName"], inplace=True)

##print('Modified Data')
##df.drop(columns = ["Performance score"], inplace=True)
##print(df)

#remove multiple columns

print('Modified Data')
df.drop(columns = ["Performance score", "Age"], inplace=True)
print(df)