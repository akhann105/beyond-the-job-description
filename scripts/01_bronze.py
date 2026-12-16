import pandas as pd
from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()

# Connect to Neo4j
driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USERNAME"),
        os.getenv("NEO4J_PASSWORD")
    )
)

# Load raw data
df = pd.read_csv("data/raw_jobs.csv")

print("\n===== BRONZE LAYER =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Convert missing values to empty strings for storage
records = df.fillna("").to_dict("records")

with driver.session() as session:

    # Remove previous bronze records to avoid repeated imports
    session.run("MATCH (n:RawJob) DETACH DELETE n").consume()

    # Import raw records into Neo4j
    session.run("""
        UNWIND $records AS row
        CREATE (j:RawJob)
        SET j = row
    """, records=records).consume()

    # Verify imported records
    result = session.run("""
        MATCH (j:RawJob)
        RETURN count(j) AS total
    """)

    print("\nRecords stored in Neo4j:", result.single()["total"])

driver.close()

print("\nBronze layer completed successfully!")