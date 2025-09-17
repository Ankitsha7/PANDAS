import pandas as pd

data = {
    "Name":['Ram', 'Shyam', 'Ghanshyam'],
    "Age":[20, 21, 30],
    "City":['Delhi', 'Mumbai','Kolkata']
}

df = pd.DataFrame(data)
print(df)

#df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", index=False)
#df.to_json("output.json", orient='records', lines=True)   