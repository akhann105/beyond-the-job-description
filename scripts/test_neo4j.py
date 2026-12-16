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

# Test the connection
driver.verify_connectivity()

print("Connected to Neo4j successfully!")

driver.close()