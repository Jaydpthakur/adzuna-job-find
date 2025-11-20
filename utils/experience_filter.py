import re

def parse_experience(text):
    """
    Extract experience requirement from text like '2 years', '3-5 yrs', etc.
    Returns min and max experience in years if found, else None.
    """
    text = text.lower()
    matches = re.findall(r'(\d+)\s?[-to]{0,2}\s?(\d*)\s?(?:years|yrs)', text)
    if matches:
        min_exp = int(matches[0][0])
        max_exp = int(matches[0][1]) if matches[0][1] else min_exp
        return min_exp, max_exp
    # handle "fresher" or "entry level" as 0 years
    if "fresher" in text or "entry level" in text:
        return 0, 0
    return None, None

def filter_by_exact_experience(jobs, experience_range="0-3"):
    min_required, max_required = map(int, experience_range.split('-'))
    filtered = []
    for job in jobs:
        min_exp, max_exp = parse_experience(job.get("description", ""))
        if min_exp is None:
            continue  # skip if experience not found
        if min_exp <= max_required and max_exp >= min_required:
            filtered.append(job)
    return filtered
