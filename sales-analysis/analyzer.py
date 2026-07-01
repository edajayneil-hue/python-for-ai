import pandas as pd
import json
import os

print("Current directory:", os.getcwd())

data_path = 'data/sales.csv'
if os.path.exists(data_path):
    print(f"Found {data_path}")
else:
    print(f"Cannot find {data_path}")
    print("Make sure you're running from the sales-analysis folder")







df = pd.read_csv('data/sales.csv')
print("CSV Data:")
print(df)
print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns")

df['total'] = df['quantity']*df['price']
print("\nWith totals:")
print(df)

os.makedirs('output', exist_ok = True)

df.to_json('output/sales_data.json', orient = 'records', indent = 2)

df.to_excel('output/sales_data.xlsx', index = False)

df.to_csv('output/sales_with_totals.csv', index = False)

print("\nFiles saved:")
print("- output/sales_data.json")
print("- output/sales_data.xlsx")
print("- output/sales_with_totals.csv")


from helpers import calculate_total, format_currency

df = pd.read_csv('data/sales.csv')

totals = []
for index, row in df.iterrows():
    total = calculate_total(row['quantity'], row['price'])
    totals.append(total)

df['total'] = totals


print("Sales Data:")
for index, row in df.iterrows():
    formatted_total = format_currency(row['total'])
    print(f"{row['product']}: {formatted_total}")


grand_total = df['total'].sum()
formatted_grand_total = format_currency(grand_total)
print(f"\nGrand Total: {formatted_grand_total}")

print(grand_total)

