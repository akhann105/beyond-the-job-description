import pandas as pd
import matplotlib.pyplot as plt
import os

# Create the output folder
os.makedirs("visualizations", exist_ok=True)

# Load aggregated datasets
skills = pd.read_csv("data/top_skills.csv")
technical = pd.read_csv("data/technical_skills.csv")
pairs = pd.read_csv("data/skill_pairs.csv")
companies = pd.read_csv("data/top_companies.csv")

# Chart settings
plt.rcParams.update({
    "font.size": 12,
    "axes.spines.top": False,
    "axes.spines.right": False
})


# Function for horizontal bar charts
def create_chart(df, column, title, color, filename):

    df = df.sort_values("Job_Count")

    fig, ax = plt.subplots(figsize=(11, 6))

    bars = ax.barh(
        df[column],
        df["Job_Count"],
        color=color
    )

    ax.bar_label(bars, padding=5)
    ax.set_title(title, fontsize=17, fontweight="bold")
    ax.set_xlabel("Number of Job Postings")

    ax.set_xlim(0, df["Job_Count"].max() * 1.18)
    ax.grid(axis="x", alpha=0.2)
    ax.set_axisbelow(True)

    plt.tight_layout()

    plt.savefig(
        "visualizations/" + filename + ".png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


# Chart 1: Overall skills
create_chart(
    skills,
    "Skill",
    "Top 10 Most Requested Skills",
    "#2563EB",
    "01_top_skills"
)


# Chart 2: Technical skills
create_chart(
    technical,
    "Skill",
    "Top 10 Selected Technical Skills",
    "#0D9488",
    "02_technical_skills"
)


# Chart 3: Technical skill pairs
top_pairs = pairs.head(10).copy()

top_pairs["Skill_Pair"] = (
    top_pairs["Skill_1"] + " + " + top_pairs["Skill_2"]
)

create_chart(
    top_pairs,
    "Skill_Pair",
    "Top 10 Technical Skill Combinations",
    "#7C3AED",
    "03_skill_pairs"
)


# Chart 4: Companies
create_chart(
    companies,
    "Company",
    "Top 10 Companies by Sampled Job Postings",
    "#D97706",
    "04_top_companies"
)

print("\nAll four visualizations saved successfully!")