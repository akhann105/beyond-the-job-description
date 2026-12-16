// Standardize communication skills
MATCH (j:Job)-[r:REQUIRES]->(s:Skill)
WHERE s.name = "communication skills"
MERGE (target:Skill {name: "communication"})
MERGE (j)-[:REQUIRES]->(target)
DELETE r;

// Standardize problem solving
MATCH (j:Job)-[r:REQUIRES]->(s:Skill)
WHERE s.name IN ["problemsolving", "problem-solving"]
MERGE (target:Skill {name: "problem solving"})
MERGE (j)-[:REQUIRES]->(target)
DELETE r;

// Remove unused skill nodes
MATCH (s:Skill)
WHERE NOT (s)--()
DELETE s;