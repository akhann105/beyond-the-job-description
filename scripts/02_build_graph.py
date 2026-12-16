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

# Load cleaned data
df = pd.read_csv("data/clean_jobs.csv")

# Convert skill strings into lists
df["job_skills"] = df["job_skills"].apply(
    lambda x: list(set(
        skill.strip() for skill in x.split(",")
        if skill.strip()
    ))
)

records = df.to_dict("records")

print("===== SILVER GRAPH =====")

with driver.session() as session:

    # Import jobs, companies and skills in batches
    for i in range(0, len(records), 250):

        batch = records[i:i + 250]

        session.run("""
            UNWIND $records AS row

            MERGE (j:Job {job_link: row.job_link})
            SET j.title = row.job_title,
                j.location = row.job_location,
                j.level = row.job_level,
                j.type = row.job_type

            MERGE (c:Company {name: row.company})
            MERGE (c)-[:POSTED]->(j)

            WITH j, row
            UNWIND row.job_skills AS skill

            MERGE (s:Skill {name: skill})
            MERGE (j)-[:REQUIRES]->(s)

        """, records=batch).consume()

        print("Imported:", min(i + 250, len(records)))

    # Display graph statistics
    for label in ["Job", "Company", "Skill"]:
        result = session.run(
            f"MATCH (n:{label}) RETURN count(n) AS total"
        )
        print(label + " nodes:", result.single()["total"])

driver.close()

print("\nSilver graph completed successfully!")