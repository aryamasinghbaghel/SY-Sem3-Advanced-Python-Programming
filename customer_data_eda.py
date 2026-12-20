
import pandas as pd

# Creating customer dataset
data = {
    'Name': ['Arya', 'Rahul', 'Priya', 'Aman', 'Sneha'],
    'Age': [20, 22, 21, 23, 20],
    'City': ['Indore', 'Bhopal', 'Delhi', 'Mumbai', 'Pune'],
    'Purchase': [1500, 2500, 1800, 3000, 2200]
}

df = pd.DataFrame(data)

# Display customer data
print("CUSTOMER DATA")
print(df)

# Display first five records
print("\nFirst Five Records:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Average purchase
print("\nAverage Purchase:", df['Purchase'].mean())

# Maximum purchase
print("\nMaximum Purchase:", df['Purchase'].max())

# Minimum purchase
print("\nMinimum Purchase:", df['Purchase'].min())

# Customers with purchases above 2000
print("\nCustomers with Purchase Above 2000:")
print(df[df['Purchase'] > 2000])

# Group customers by city
print("\nCustomer Count by City:")
print(df.groupby('City')['Name'].count())
