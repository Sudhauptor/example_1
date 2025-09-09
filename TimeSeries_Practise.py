from importlib.resources.readers import remove_duplicates

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('AirQualityUCI.csv', sep = ';', decimal = ',')
print(df)

duplicates = df[df.duplicated()]
print(duplicates)

df = df.drop_duplicates()
print(df)

df = df.drop(['Unnamed: 15', 'Unnamed: 16'], axis=1, inplace=False)
print(df)

df = df[df['Date'].notnull()]
df = df.isna().sum()
print(df)

plt.plot(df['T'])
plt.show()

