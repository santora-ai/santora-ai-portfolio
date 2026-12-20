import pandas as pd

df = pd.read_csv('../week-02/messy_sales.csv')
rows_in = len(df)

df['product'] = df['product'].str.strip()
df['amount'] = df['amount'].str.replace('$', '', regex=False)
df['amount'] = df['amount'].str.replace(',', '', regex=False)
df['amount'] = df['amount'].str.strip()
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df = df.dropna()

df['revenue'] = df['amount'] * df['quantity']

df.to_csv('tidy_sales_panda.csv', index=False)

print('Rows in:', rows_in)
print('Rows out:', len(df))
print('Total revenue:', df['revenue'].sum())


