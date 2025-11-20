import os
from dotenv import load_dotenv

def load_config():
    load_dotenv()
    return {
        "app_id": os.getenv("ADZUNA_APP_ID"),
        "app_key": os.getenv("ADZUNA_APP_KEY"),
        "country": os.getenv("COUNTRY", "in"),
        "keywords": os.getenv("SEARCH_KEYWORDS", "Software Engineer"),
        "location": os.getenv("SEARCH_LOCATION", "Remote"),
        "limit": int(os.getenv("RESULT_LIMIT", 20)),
        "exact_experience": os.getenv("EXACT_EXPERIENCE", None)
    }
