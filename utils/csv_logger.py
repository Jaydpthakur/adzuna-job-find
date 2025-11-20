import pandas as pd
import os

def save_jobs_to_csv(jobs, filename="data/jobs_collected.csv"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df = pd.DataFrame(jobs)
    df.to_csv(filename, index=False)
    print(f"✅ Saved {len(jobs)} jobs to {filename}")
