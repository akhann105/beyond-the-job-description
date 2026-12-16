# Beyond the Job Description
### A Graph-Based Analysis of Technical Skill Demand

## Project Overview

This project explores job postings to better understand the skills employers are looking for and which technical skills are commonly requested together. The project uses Neo4j as a graph database and follows the Medallion architecture to turn raw data into meaningful insights.

## Technologies Used

- Python
- Neo4j Aura
- Cypher
- Pandas
- Matplotlib
- Git and GitHub

## Dataset

The data comes from the [1.3M LinkedIn Jobs & Skills (2024)](https://www.kaggle.com/datasets/asaniczka/1-3m-linkedin-jobs-and-skills-2024) dataset published by asaniczka on Kaggle.

A random sample of 5,000 job postings was selected using a fixed random seed. The job postings and skills datasets were joined using the job_link column.
The original dataset is provided by asaniczka under the Open Data Commons Attribution License (ODC-By).
## Medallion Architecture

### Bronze Layer — Raw Data

- Selected 5,000 job postings.
- Combined job information with required skills.
- Imported raw records into Neo4j.
- Verified the number of rows and columns.

### Silver Layer — Data Cleaning

- Checked for duplicate rows and job links.
- Identified 213 records with missing skill information.
- Removed incomplete records.
- Standardized skill names.
- Created relationships between jobs, companies, and skills.

### Gold Layer — Data Analysis

Used Cypher queries to find the most requested skills, selected technical skills, common skill combinations, and companies with the most postings in the sample.

## Data Cleaning Results

| Metric | Before | After |
|---|---:|---:|
| Job postings | 5,000 | 4,787 |
| Columns | 7 | 7 |
| Duplicate rows | 0 | 0 |
| Missing values | 213 | 0 |

## Why Neo4j?

Neo4j was selected because job postings naturally contain relationships between companies, jobs, and skills. A graph database makes it easier to explore these connections, especially when finding skills that are commonly requested together.

The graph uses three main node types:

- Company
- Job
- Skill

Companies are connected to jobs through POSTED relationships, and jobs are connected to skills through REQUIRES relationships.

## Visualizations

### Most Requested Skills

![Overall Skills](visualizations/01_top_skills.png)

Communication was the most requested skill, appearing in 2,037 job postings.

### Technical Skill Demand

![Technical Skills](visualizations/02_technical_skills.png)

Among the selected technical skills, data analysis ranked first, followed by Excel, Python, and SQL.

### Technical Skill Combinations

![Skill Combinations](visualizations/03_skill_pairs.png)

Python and SQL were the most common combination among the selected technical skills, appearing together in 37 job postings.

### Companies by Job Postings

![Companies](visualizations/04_top_companies.png)

Health eCareers had the highest number of postings in the sample, with 165 postings.

## How to Run

1. Download the original dataset from Kaggle.
2. Place job_skills.csv and linkedin_job_postings.csv inside the data folder.
3. Create a Python virtual environment.
4. Install dependencies using `pip install -r requirements.txt`.
5. Create a .env file containing NEO4J_URI, NEO4J_USERNAME, and NEO4J_PASSWORD.
6. Run the following scripts from the project root in order:

- `python scripts/00_prepare_data.py`
- `python scripts/01_bronze.py`
- `python scripts/02_silver.py`
- `python scripts/02_build_graph.py`

Run the queries in scripts/02_standardize_skills.cypher using the Neo4j Query workspace.

Then run:

- `python scripts/03_gold.py`
- `python scripts/04_visualize.py`

Use a dedicated Neo4j database or instance for this project.

## Limitations

The analysis is based on a sample of 2024 job postings across different industries and does not represent the entire job market. The technical skills analysis focuses on 20 selected skills using exact name matching. Some variations in skill names may remain.

## Conclusion

This project demonstrates how raw data can be cleaned, transformed, stored in a graph database, and used to produce meaningful visualizations. It also highlights the importance of both technical and general skills in job postings.

## Author

Ahtisham Khan

Big Data: Tools and Techniques — Fall 2026