import pandas as pd 

df = pd.read_csv('../week-02/messy_sales.csv')

print(df)
print(df.dtypes)

df['product'] = df['product'].str.strip()
df['amount'] = df['amount'].str.replace('$', '', regex=False)
df['amount'] = df['amount'].str.replace(',', '', regex=False)
df['amount'] = df['amount'].str.strip()
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df = df.dropna()

print(df)
print(df.dtypes)

df['revenue'] = df['amount'] * df['quantity']
print(df['revenue'].sum())
print(df.groupby('product')['revenue'].sum())

