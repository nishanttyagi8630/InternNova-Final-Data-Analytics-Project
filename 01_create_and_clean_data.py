import pandas as pd
import numpy as np

np.random.seed(42)
rows = 520

order_ids = [f"ORD-{1001 + i}" for i in range(500)]
order_ids = order_ids + order_ids[:20]

categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Beauty']
regions = ['North', 'South', 'East', 'West']
payment_modes = ['UPI', 'Credit Card', 'Debit Card', 'Cash on Delivery']

data = {
    'Order_ID': order_ids,
    'Order_Date': pd.date_range(start='2025-01-01', periods=rows, freq='16h').strftime('%Y-%m-%d'),
    'Region': np.random.choice(regions, rows),
    'Category': np.random.choice(categories, rows, p=[0.30, 0.25, 0.20, 0.15, 0.10]),
    'Quantity': np.random.randint(1, 6, rows),
    'Unit_Price': np.random.choice([499, 899, 1299, 2499, 4999, 9999, 15999], rows),
    'Discount_Pct': np.random.choice([0, 5, 10, 15, 20], rows),
    'Customer_Rating': np.random.choice([1, 2, 3, 4, 5, np.nan], rows, p=[0.05, 0.08, 0.17, 0.35, 0.30, 0.05]),
    'Payment_Mode': np.random.choice(payment_modes, rows)
}

df = pd.DataFrame(data)
df.loc[15:22, 'Region'] = np.nan
df.loc[45:49, 'Quantity'] = np.nan

df.to_csv('data/raw_ecommerce_sales.csv', index=False)
print("Raw dataset saved! Shape:", df.shape)

duplicates_count = df.duplicated(subset=['Order_ID']).sum()
print(f"Duplicate rows found: {duplicates_count}")
df = df.drop_duplicates(subset=['Order_ID']).copy()

df['Region'] = df['Region'].fillna(df['Region'].mode()[0])
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
df['Customer_Rating'] = df['Customer_Rating'].fillna(round(df['Customer_Rating'].mean(), 1))

df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Quantity'] = df['Quantity'].astype(int)
df['Gross_Sales'] = df['Quantity'] * df['Unit_Price']
df['Discount_Amount'] = df['Gross_Sales'] * (df['Discount_Pct'] / 100)
df['Net_Revenue'] = df['Gross_Sales'] - df['Discount_Amount']

margin_map = {'Electronics': 0.18, 'Clothing': 0.35, 'Home & Kitchen': 0.28, 'Books': 0.40, 'Beauty': 0.45}
df['Profit'] = round(df['Net_Revenue'] * df['Category'].map(margin_map), 2)
df['Month'] = df['Order_Date'].dt.strftime('%Y-%m')

print("Missing values after cleaning:\n", df.isnull().sum())
print("Cleaned dataset shape:", df.shape)

df.to_csv('data/cleaned_ecommerce_sales.csv', index=False)
print("Cleaned dataset saved successfully!")
