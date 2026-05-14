import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('scanner_data.csv')

# Drop unnamed index column
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

# Fix Date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Fix Quantity column
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')

# Fix Sales_Amount column
df['Sales_Amount'] = pd.to_numeric(df['Sales_Amount'], errors='coerce')

# Drop rows with null critical values
df.dropna(subset=['Date', 'Quantity', 'Sales_Amount'], inplace=True)

# ── ANALYSIS ──────────────────────────────────────────

# Total Revenue
total_revenue = df['Sales_Amount'].sum()
print(f"Total Revenue: ${total_revenue:,.2f}")

# Peak Month
df['Month'] = df['Date'].dt.to_period('M')
monthly_revenue = df.groupby('Month')['Sales_Amount'].sum()
peak_month = monthly_revenue.idxmax()
print(f"Peak Month: {peak_month}")

# Top Category
top_category = df.groupby('SKU_Category')['Sales_Amount'].sum().idxmax()
print(f"Top Category: {top_category}")

# ── CHARTS ────────────────────────────────────────────

# Monthly Revenue Chart
monthly_revenue.plot(kind='line', figsize=(12, 5), title='Monthly Revenue')
plt.ylabel('Sales Amount')
plt.tight_layout()
plt.savefig('Monthly Revenue chart.png')
plt.show()

# Top Categories Chart
top_categories = df.groupby('SKU_Category')['Sales_Amount'].sum().sort_values(ascending=False).head(10)
top_categories.plot(kind='bar', figsize=(12, 5), title='Top Categories')
plt.ylabel('Sales Amount')
plt.tight_layout()
plt.savefig('Top Categories Chart.png')
plt.show()

















