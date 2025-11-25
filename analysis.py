# Inventory turnover analysis - generated with Jules (ChatGPT Codex)
import pandas as pd
import matplotlib.pyplot as plt

# Quarterly inventory turnover ratio data
data = {
    'Quarter': ['Q1', 'Q2', 'Q3', 'Q4'],
    'Inventory_Turnover': [0.23, 1.48, 4.66, 6.91]
}

df = pd.DataFrame(data)
df['Average'] = df['Inventory_Turnover'].mean()

# Industry benchmark
industry_target = 8

# Plotting the trend vs industry benchmark
plt.figure(figsize=(10,6))
plt.plot(df['Quarter'], df['Inventory_Turnover'], marker='o', linestyle='-', label='Company Inventory Turnover')
plt.axhline(y=industry_target, color='r', linestyle='--', label='Industry Target (8)')
plt.title('Quarterly Inventory Turnover Analysis - 2024')
plt.xlabel('Quarter')
plt.ylabel('Inventory Turnover Ratio')
plt.ylim(0, max(df['Inventory_Turnover'].max(), industry_target)+2)
plt.grid(True)
plt.legend()
plt.savefig('inventory_turnover_trend.png')
plt.show()

# Print summary
print("Quarterly Inventory Turnover:")
print(df)
print(f"\nAverage Inventory Turnover: {df['Average'][0]:.2f}")
