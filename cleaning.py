import pandas as pd

df = pd.read_csv("employees.csv")

print(df)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates().copy()

print("\nAfter Removing Duplicates:")
print(df)
# Fill missing age using mean
df["Age"] = df["Age"].fillna(df["Age"].mean()).round(2)

# Fill missing salary using median
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

# Fill missing city
df["City"] = df["City"].fillna("Unknown")

print("\nAfter Filling Missing Values:")
print(df)
print("\nRemaining Missing Values:")
print(df.isnull().sum())
# Export cleaned data
df.to_csv("cleaned_employees.csv", index=False)

print("\nCleaned CSV file saved successfully!")
# Read the exported CSV file
cleaned_df = pd.read_csv("cleaned_employees.csv")

print("\nCleaned Data:")
print(cleaned_df)

print("\nMissing Values:")
print(cleaned_df.isnull().sum())

print("\nDuplicate Rows:")
print(cleaned_df.duplicated().sum())

print("\nDataset Shape:")
print(cleaned_df.shape)