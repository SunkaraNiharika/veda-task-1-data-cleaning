import pandas as pd

RAW_FILE = "data/raw_titanic.csv"
CLEAN_FILE = "data/cleaned_titanic.csv"

df = pd.read_csv(RAW_FILE)

print("BEFORE CLEANING")
print(df.info())
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# Standardize text
for col in ["Name", "Sex", "Ticket", "Cabin", "Embarked"]:
    df[col] = df[col].astype("string").str.strip()

df["Sex"] = df["Sex"].str.lower()
df["Embarked"] = df["Embarked"].str.upper()

# Convert numeric columns
for col in ["PassengerId", "Survived", "Pclass", "Age", "SibSp", "Parch", "Fare"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Cabin"] = df["Cabin"].fillna("Unknown")

# Remove exact duplicates
df = df.drop_duplicates().reset_index(drop=True)

# Save
df.to_csv(CLEAN_FILE, index=False)

print("\nAFTER CLEANING")
print(df.info())
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print(f"\nSaved cleaned dataset to {CLEAN_FILE}")
