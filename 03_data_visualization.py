import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/cleaned_ecommerce_sales.csv')
sns.set_style("whitegrid")

# Chart 1: Total Revenue & Profit by Category
plt.figure(figsize=(9, 5))
cat_data = df.groupby('Category')[['Net_Revenue', 'Profit']].sum().reset_index()
cat_melted = cat_data.melt(id_vars='Category', var_name='Metric', value_name='Amount')
sns.barplot(data=cat_melted, x='Category', y='Amount', hue='Metric', palette=['#2563eb', '#10b981'])
plt.title('Total Net Revenue and Profit by Product Category', fontsize=13, fontweight='bold')
plt.xlabel('Product Category')
plt.ylabel('Amount (INR)')
plt.tight_layout()
plt.savefig('charts/01_category_revenue_profit.png', dpi=300)
plt.close()

# Chart 2: Monthly Sales Revenue Trend
plt.figure(figsize=(10, 5))
monthly_sales = df.groupby('Month')['Net_Revenue'].sum().reset_index()
plt.plot(monthly_sales['Month'], monthly_sales['Net_Revenue'], marker='o', color='#1d4ed8', linewidth=2.5)
plt.title('Monthly Net Revenue Trend', fontsize=13, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Net Revenue (INR)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('charts/02_monthly_revenue_trend.png', dpi=300)
plt.close()

# Chart 3: Region-wise Sales Share (Pie Chart)
plt.figure(figsize=(7, 7))
region_sales = df.groupby('Region')['Net_Revenue'].sum()
plt.pie(region_sales, labels=region_sales.index, autopct='%1.1f%%', startangle=140,
        colors=['#3b82f6', '#06b6d4', '#8b5cf6', '#f59e0b'])
plt.title('Net Revenue Share by Region', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/03_region_sales_share.png', dpi=300)
plt.close()

# Chart 4: Payment Mode Preference Count
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Payment_Mode', hue='Payment_Mode',
              order=df['Payment_Mode'].value_counts().index, palette='viridis', legend=False)
plt.title('Customer Payment Mode Distribution', fontsize=13, fontweight='bold')
plt.xlabel('Payment Method')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('charts/04_payment_mode_distribution.png', dpi=300)
plt.close()

# Chart 5: Correlation Heatmap
plt.figure(figsize=(8, 6))
corr_cols = ['Quantity', 'Unit_Price', 'Discount_Pct', 'Net_Revenue', 'Profit', 'Customer_Rating']
sns.heatmap(df[corr_cols].corr(), annot=True, cmap='Blues', fmt='.2f')
plt.title('Feature Correlation Heatmap', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/05_correlation_heatmap.png', dpi=300)
plt.close()

print("All 5 visualizations saved in 'charts/' folder!")
