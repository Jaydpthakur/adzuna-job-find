from utils.config_loader import load_config
from utils.csv_logger import save_jobs_to_csv
from utils.experience_filter import filter_by_exact_experience
from adzuna_api import fetch_adzuna_jobs

def main():
    config = load_config()
    print(f"🔍 Searching jobs: {config['keywords']} in {config['location']}")

    jobs = fetch_adzuna_jobs(
        config["app_id"],
        config["app_key"],
        config["country"],
        config["keywords"],
        config["location"],
        config["limit"]
    )

    print(f"✅ Found {len(jobs)} jobs from API")

    if config.get("exact_experience"):
        jobs = filter_by_exact_experience(jobs, config["exact_experience"])
        print(f"✅ After filtering: {len(jobs)} jobs match experience {config['exact_experience']} years")

    save_jobs_to_csv(jobs)

    print("\nJob Details:")
    for job in jobs:
        print(f"Title: {job['title']}")
        print(f"Company: {job['company']}")
        print(f"Location: {job['location']}")
        print(f"Category: {job['category']}")
        print(f"Salary Min: {job['salary_min']}")
        print(f"Salary Max: {job['salary_max']}")
        print(f"Description: {job['description']}")
        print(f"Apply Link: {job['redirect_url']}")
        print("-" * 50)

if __name__ == "__main__":
    main()
