import pandas as pd

# Load raw data
df = pd.read_csv("data/raw_jobs.csv")

print("===== SILVER LAYER =====")
print("\nOriginal rows:", len(df))
print("Original columns:", len(df.columns))

# Check data quality
print("\nDuplicate rows:", df.duplicated().sum())
print("Duplicate job links:", df["job_link"].duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())

# Remove duplicate records
clean_df = df.drop_duplicates()
clean_df = clean_df.drop_duplicates(subset=["job_link"])

# Remove empty and whitespace-only values
clean_df = clean_df.replace(r"^\s*$", pd.NA, regex=True)

# Remove records with missing information
clean_df = clean_df.dropna()

# Remove unnecessary spaces
for column in clean_df.columns:
    clean_df[column] = clean_df[column].str.strip()

# Standardize skills to lowercase
clean_df["job_skills"] = clean_df["job_skills"].str.lower()

# Save cleaned data
clean_df.to_csv("data/clean_jobs.csv", index=False)

# Display final results
print("\n===== CLEANED DATA =====")
print("Rows:", len(clean_df))
print("Columns:", len(clean_df.columns))
print("Rows removed:", len(df) - len(clean_df))
print("Remaining duplicates:", clean_df.duplicated().sum())
print("Remaining missing values:", clean_df.isnull().sum().sum())

print("\nCleaned dataset saved successfully!")