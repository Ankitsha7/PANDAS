# 1) how big data is 
# 2) how many columns are there
# 3) how many rows are there
# 4) what is the data type of each column
## shape and columns 

import pandas as pd 

data = {
    "Name":['Ram', 'Shyam', 'Ghanshyam', 'Ravi', 'Sita', 'Gita', 'Ankit', 'Ashok'],
    "Age":[20, 21, 30, 25, 22, 28, 24, 23],
    "Salary":[20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000],
    "Performance score":[85, 90, 95, 80, 75, 88, 92, 89]
}
df = pd.DataFrame(data)
print(df)
print(f'Shape: {df.shape}')
print(f'column Names: {df.columns}')