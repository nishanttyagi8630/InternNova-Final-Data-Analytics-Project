import pandas as pd

df = pd.read_csv('data/cleaned_ecommerce_sales.csv')

print("========== 1. DESCRIPTIVE STATISTICS ==========")
cols = ['Quantity', 'Unit_Price', 'Discount_Pct', 'Net_Revenue', 'Profit', 'Customer_Rating']
print(df[cols].describe().round(2))

print("\n========== 2. CATEGORY-WISE PERFORMANCE ==========")
cat_summary = df.groupby('Category').agg(
    Total_Orders=('Order_ID', 'count'),
    Total_Units=('Quantity', 'sum'),
    Total_Revenue=('Net_Revenue', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Avg_Rating=('Customer_Rating', 'mean')
).round(2).sort_values(by='Total_Revenue', ascending=False)
print(cat_summary)

print("\n========== 3. REGION-WISE REVENUE & PROFIT ==========")
reg_summary = df.groupby('Region')[['Net_Revenue', 'Profit']].sum().round(2).sort_values(by='Net_Revenue', ascending=False)
print(reg_summary)

print("\n========== 4. PAYMENT MODE DISTRIBUTION ==========")
print(df['Payment_Mode'].value_counts())

print("\n========== 5. CORRELATION MATRIX ==========")
print(df[cols].corr().round(2))

print("\n========== 6. OUTLIER DETECTION (IQR METHOD ON NET REVENUE) ==========")
Q1 = df['Net_Revenue'].quantile(0.25)
Q3 = df['Net_Revenue'].quantile(0.75)
IQR = Q3 - Q1
upper_limit = Q3 + 1.5 * IQR
outliers = df[df['Net_Revenue'] > upper_limit]
print(f"Upper Threshold for Revenue: {upper_limit:.2f}")
print(f"Total High-Value Outlier Orders: {len(outliers)}")
