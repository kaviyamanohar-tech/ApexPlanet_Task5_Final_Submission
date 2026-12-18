import pandas as pd

# 1. Load dataset
df = pd.read_csv("Superstore_Cleaned.csv")

print("Dataset loaded successfully!")

# 2. Data cleaning
df.drop_duplicates(inplace=True)
df.dropna(subset=['Sales', 'Profit', 'Quantity'], inplace=True)

# 3. Save processed data
df.to_csv("Superstore_Processed.csv", index=False)

print("Data cleaning completed!")

# 4. Calculate KPIs
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()

kpi_summary = pd.DataFrame({
    'KPI': ['Total Sales', 'Total Profit', 'Total Orders'],
    'Value': [total_sales, total_profit, total_orders]
})

print(kpi_summary)

# 5. Export to Excel
kpi_summary.to_excel("Superstore_KPI_Report.xlsx", index=False)

print("Automation completed successfully!")
