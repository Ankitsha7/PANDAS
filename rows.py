# head ()
# tail ()
import pandas as pd
#df = pd.read_excel("pandas_tips_tricks/SampleSuperstore.xlsx")
#df = pd.read_csv("D:\PYTHON VSCODE\pandas_tips_tricks\sales_data_sample.csv", encoding='latin1')
df = pd.read_json("D:\PYTHON VSCODE\pandas_tips_tricks\sample_Data.json")
print('Displaying the first 10 rows of the DataFrame')
print(df.head(10))

print('Displaying the last 10 rows of the DataFrame')
print(df.tail(10))



print(df)