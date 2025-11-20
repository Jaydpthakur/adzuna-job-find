import requests

def fetch_adzuna_jobs(app_id, app_key, country, keywords, location, limit=20):
    base_url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/1"

    # handle remote properly
    if location.lower() == "remote":
        location_param = ""
        search_terms = f"{keywords} remote"
    else:
        location_param = location
        search_terms = keywords

    params = {
        "app_id": app_id,
        "app_key": app_key,
        "results_per_page": limit,
        "what": search_terms,
        "where": location_param,
        "content-type": "application/json"
    }

    response = requests.get(base_url, params=params)
    if response.status_code != 200:
        print(f"❌ API Error {response.status_code}: {response.text}")
        return []

    data = response.json()
    jobs = []
    for item in data.get("results", []):
        jobs.append({
            "title": item.get("title"),
            "company": item.get("company", {}).get("display_name"),
            "location": item.get("location", {}).get("display_name"),
            "category": item.get("category", {}).get("label"),
            "salary_min": item.get("salary_min"),
            "salary_max": item.get("salary_max"),
            "redirect_url": item.get("redirect_url"),
            "description": (item.get("description") or "").replace("\n", " ")[:500]
        })
    return jobs
