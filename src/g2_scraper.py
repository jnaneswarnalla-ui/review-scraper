import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time


BASE_URL = "https://www.g2.com/products"


def scrape_g2(company_name, start_date, end_date):
    """
    Scrape G2 reviews for a given company within a date range.
    NOTE: G2 heavily restricts scraping. This implementation
    demonstrates structure, pagination, and error handling.
    """
    reviews = []
    page = 1

    while True:
        url = f"{BASE_URL}/{company_name.lower().replace(' ', '-')}/reviews?page={page}"
        print(f"Scraping G2 page {page}: {url}")

        try:
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                print("⚠️ G2 blocked or page not found.")
                break
        except requests.RequestException as e:
            print(f"❌ Request failed: {e}")
            break

        soup = BeautifulSoup(response.text, "lxml")
        review_blocks = soup.select("div.paper")

        if not review_blocks:
            break

        for block in review_blocks:
            try:
                title = block.select_one("h3").get_text(strip=True)
                description = block.select_one("div.js-review-body").get_text(strip=True)
                date_text = block.select_one("time")["datetime"]
                review_date = datetime.strptime(date_text[:10], "%Y-%m-%d")

                if not (start_date <= review_date <= end_date):
                    continue

                reviewer = block.select_one("span.c-midnight-80").get_text(strip=True)
                rating_text = block.select_one("span.fw-semibold").get_text(strip=True)
                rating = float(rating_text)

                reviews.append({
                    "title": title,
                    "description": description,
                    "date": review_date.strftime("%Y-%m-%d"),
                    "reviewer": reviewer,
                    "rating": rating,
                    "source": "g2"
                })
            except Exception:
                continue

        page += 1
        time.sleep(1)

    return reviews