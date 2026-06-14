import pandas as pd
import numpy as np

df = pd.read_csv('Klasifikasi Tingkat Kemiskinan di Indonesia.csv', delimiter=';')
df = df.drop(['Provinsi', 'Kab/Kota'], axis=1)

print("Before conversion:")
print(df.dtypes)
print("\n")

for col in df.columns:
    if df[col].dtype == 'object' and col != 'Klasifikasi Kemiskinan':
        print(f"Converting {col}")
        print(f"Sample values: {df[col].head(3).tolist()}")
        df[col] = df[col].str.replace(',', '.').astype(float)

print("\nAfter conversion:")
print(df.dtypes)
print("\nNull values:")
print(df.isnull().sum())
print("\nFirst few rows:")
print(df.head())
