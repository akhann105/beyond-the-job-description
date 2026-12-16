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

# Selected technical skills
technical_skills = [
    "python", "java", "javascript", "sql",
    "c++", "c#", "r", "html", "css",
    "excel", "tableau", "power bi",
    "aws", "azure", "docker", "git",
    "machine learning", "data analysis",
    "mongodb", "linux"
]

# Run a query and save its results
def run_query(query, filename):
    with driver.session() as session:
        result = session.run(query, skills=technical_skills)
        df = pd.DataFrame(result.data())

    df.to_csv("data/" + filename + ".csv", index=False)

    print("\n=====", filename, "=====")
    print(df.to_string(index=False))


# Query 1: Top 10 overall skills
run_query("""
    MATCH (j:Job)-[:REQUIRES]->(s:Skill)
    RETURN s.name AS Skill,
           count(DISTINCT j) AS Job_Count
    ORDER BY Job_Count DESC, Skill
    LIMIT 10
""", "top_skills")


# Query 2: Top 10 technical skills
run_query("""
    MATCH (j:Job)-[:REQUIRES]->(s:Skill)
    WHERE s.name IN $skills
    RETURN s.name AS Skill,
           count(DISTINCT j) AS Job_Count
    ORDER BY Job_Count DESC, Skill
    LIMIT 10
""", "technical_skills")


# Query 3: Technical skills requested together
run_query("""
    MATCH (s1:Skill)<-[:REQUIRES]-
          (j:Job)-[:REQUIRES]->(s2:Skill)
    WHERE s1.name IN $skills
      AND s2.name IN $skills
      AND s1.name < s2.name
    RETURN s1.name AS Skill_1,
           s2.name AS Skill_2,
           count(DISTINCT j) AS Job_Count
    ORDER BY Job_Count DESC
""", "skill_pairs")


# Query 4: Top 10 companies
run_query("""
    MATCH (c:Company)-[:POSTED]->(j:Job)
    RETURN c.name AS Company,
           count(DISTINCT j) AS Job_Count
    ORDER BY Job_Count DESC, Company
    LIMIT 10
""", "top_companies")

driver.close()

print("\nGold layer completed successfully!")