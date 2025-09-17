import pandas as pd
data = {
    "Name":['Ram', 'Shyam', 'Ghanshyam'],
    "Age":[20, 21, 30],
    "City":['Delhi', 'Mumbai','Kolkata']
}

df = pd.DataFrame(data)



print('Displaying the info of dataset')
print(df.info())