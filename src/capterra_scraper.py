import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time


BASE_URL = "https://www.capterra.com/p"


def scrape_capterra(company_name, start_date, end_date):
    """
    Scrape Capterra reviews for a given company within a date range.
    This implementation focuses on pagination, filtering, and structure.
    """
    reviews = []
    page = 1

    while True:
        url = f"{BASE_URL}/{company_name.lower().replace(' ', '-')}/reviews?page={page}"
        print(f"Scraping Capterra page {page}: {url}")

        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=10
            )
            if response.status_code != 200:
                print("⚠️ Page not accessible or blocked.")
                break
        except requests.RequestException as e:
            print(f"❌ Request failed: {e}")
            break

        soup = BeautifulSoup(response.text, "lxml")
        review_blocks = soup.select("div.review")

        if not review_blocks:
            break

        for block in review_blocks:
            try:
                title = block.select_one("h3").get_text(strip=True)
                description = block.select_one("p").get_text(strip=True)

                date_text = block.select_one("time").get_text(strip=True)
                review_date = datetime.strptime(date_text, "%B %d, %Y")

                if not (start_date <= review_date <= end_date):
                    continue

                reviewer = block.select_one("span.reviewer").get_text(strip=True)

                rating_element = block.select_one("span.star-rating")
                rating = float(rating_element["data-rating"]) if rating_element else None

                reviews.append({
                    "title": title,
                    "description": description,
                    "date": review_date.strftime("%Y-%m-%d"),
                    "reviewer": reviewer,
                    "rating": rating,
                    "source": "capterra"
                })
            except Exception:
                continue

        page += 1
        time.sleep(1)

    return reviews