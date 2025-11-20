# Adzuna Job Search

A Python script to fetch job listings from the Adzuna API, filter them by experience, and save the results to a CSV file.

## Features

- Fetches job data from Adzuna API
- Supports searching by keywords and location (including remote)
- Filters jobs by exact years of experience
- Saves filtered results to a CSV file in the `data/` directory

## Prerequisites

- Python 3.6+
- Adzuna API credentials (app_id and app_key)

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `.env` file in the project root with your Adzuna API credentials and search parameters:

```
ADZUNA_APP_ID=your_adzuna_app_id
ADZUNA_APP_KEY=your_adzuna_app_key
COUNTRY=in
SEARCH_KEYWORDS=Software Engineer
SEARCH_LOCATION=Remote
RESULT_LIMIT=20
EXACT_EXPERIENCE=3
```

- `ADZUNA_APP_ID` and `ADZUNA_APP_KEY`: Your Adzuna API credentials.
- `COUNTRY`: Country code (default: in for India).
- `SEARCH_KEYWORDS`: Job search keywords (default: Software Engineer).
- `SEARCH_LOCATION`: Location for search (default: Remote). Use "Remote" for remote jobs.
- `RESULT_LIMIT`: Number of results to fetch (default: 20).
- `EXACT_EXPERIENCE`: Filter jobs by exact years of experience (optional).

## Usage

Run the main script:

```bash
python main.py
```

The script will:
1. Load configuration from `.env`.
2. Fetch jobs from Adzuna API.
3. Apply experience filter if specified.
4. Save the results to `data/jobs_collected.csv`.

## Output

Jobs are saved to `data/jobs_collected.csv` with the following columns:
- title
- company
- location
- category
- salary_min
- salary_max
- redirect_url
- description

## Dependencies

- requests: For API calls
- pandas: For data manipulation and CSV export
- python-dotenv: For loading environment variables

## License

This project is open-source. Feel free to use and modify.