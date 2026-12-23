import pandas as pd
import sqlite3
from collections import Counter
import matplotlib.pyplot as plt

jobs = pd.read_csv("data/jobs.csv")
jobs["salary_pln"] = pd.to_numeric(jobs["salary_pln"], errors="coerce")

print("Number of offers:", len(jobs))
print("Median listed salary:", jobs["salary_pln"].median())

skills = []
for row in jobs["skills"].dropna():
    skills.extend([s.strip() for s in row.split(";")])

skill_counts = pd.Series(Counter(skills)).sort_values(ascending=False)
print("\nMost common skills:")
print(skill_counts)

skill_counts.plot(kind="bar", title="Skills mentioned in the sample")
plt.ylabel("Number of offers")
plt.tight_layout()
plt.savefig("skills.png")
plt.show()

con = sqlite3.connect("jobs.db")
jobs.to_sql("job_offers", con, if_exists="replace", index=False)
con.close()
