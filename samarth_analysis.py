import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading datasets...")
crops_df = pd.read_csv("crops_tn.csv")
rainfall_df = pd.read_csv("rainfall_tn.csv")

print("\n Crops Data Preview:\n", crops_df.head())
print("\n Rainfall Data Preview:\n", rainfall_df.head())

print("\n Cleaning data...")

crops_df['Year'] = crops_df['Year'].astype(str).str[:4].astype(int)
rainfall_df['Year'] = rainfall_df['Year'].astype(str).str[:4].astype(int)

crops_df = crops_df.dropna().drop_duplicates()
rainfall_df = rainfall_df.dropna().drop_duplicates()

print(" Data cleaned successfully!")
print("Crops data shape:", crops_df.shape)
print("Rainfall data shape:", rainfall_df.shape)

print("\n Merging datasets...")
merged_df = pd.merge(crops_df, rainfall_df, on='Year', how='inner')
print(" Merged Data Preview:\n", merged_df.head())

print("\n Generating visualizations...")

plt.figure(figsize=(10,6))
sns.lineplot(x='Year', y='Paddy (Rice) in Productivity Kg/Hec', data=merged_df, marker='o')
plt.title('Paddy Productivity Over the Years (Tamil Nadu)')
plt.xlabel('Year')
plt.ylabel('Productivity (Kg/Hec)')
plt.grid(True)
plt.tight_layout()
plt.show(block=False)
plt.pause(3)
plt.close()


plt.figure(figsize=(10,6))
sns.barplot(x='Year', y='Actual Total in mm', data=merged_df, palette='Blues_d')
plt.title('Total Annual Rainfall Over the Years (Tamil Nadu)')
plt.xlabel('Year')
plt.ylabel('Rainfall (mm)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show(block=False)
plt.pause(3)
plt.close()


print("\n Analyzing correlation between rainfall and productivity...")

corr_value = merged_df['Actual Total in mm'].corr(
    merged_df['Paddy (Rice) in Productivity Kg/Hec']
)

print(f"🔹 Correlation between Rainfall and Paddy Productivity: {corr_value:.2f}")

plt.figure(figsize=(8,6))
sns.regplot(
    x='Actual Total in mm',
    y='Paddy (Rice) in Productivity Kg/Hec',
    data=merged_df,
    scatter_kws={'color':'green'},
    line_kws={'color':'red'}
)
plt.title('Rainfall vs Paddy Productivity (Tamil Nadu)')
plt.xlabel('Actual Total Rainfall (mm)')
plt.ylabel('Paddy Productivity (Kg/Hec)')
plt.tight_layout()
plt.show(block=False)
plt.pause(3)
plt.close()


print("\n Analysis completed successfully!")