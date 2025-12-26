import requests
from datetime import datetime


def normalize_company_name(company_name: str) -> str:
    """
    Convert company name into URL-friendly format.
    Example: 'Fresh Works' -> 'fresh-works'
    """
    return company_name.lower().strip().replace(" ", "-")


def is_date_in_range(review_date: datetime, start_date: datetime, end_date: datetime) -> bool:
    """
    Check if review date falls within the given range.
    """
    return start_date <= review_date <= end_date


def safe_get_text(element, default=""):
    """
    Safely extract text from a BeautifulSoup element.
    """
    try:
        return element.get_text(strip=True)
    except Exception:
        return default


def safe_request(url, headers=None, timeout=10):
    """
    Wrapper around requests.get with error handling.
    """
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        if response.status_code == 200:
            return response
        else:
            print(f"⚠️ Non-200 status code: {response.status_code}")
            return None
    except requests.RequestException as e:
        print(f"❌ Request failed: {e}")
        return None