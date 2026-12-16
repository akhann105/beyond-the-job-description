import pandas as pd

# Load the original datasets
jobs = pd.read_csv("data/linkedin_job_postings.csv")
skills = pd.read_csv("data/job_skills.csv")

# Display original dataset dimensions
print("Original job postings:", jobs.shape)
print("Original job skills:", skills.shape)

# Select relevant columns
jobs = jobs[[
    "job_link",
    "job_title",
    "company",
    "job_location",
    "job_level",
    "job_type"
]]

# Select 5,000 random job postings
jobs = jobs.sample(n=5000, random_state=42)

# Combine jobs with their required skills
raw_data = jobs.merge(skills, on="job_link", how="left")

# Save the raw dataset
raw_data.to_csv("data/raw_jobs.csv", index=False)

print("\n--- RAW DATA ---")
print("Rows:", raw_data.shape[0])
print("Columns:", raw_data.shape[1])
print("\nFirst 5 records:")
print(raw_data.head().to_string(index=False))

print("\nRaw dataset saved successfully!")