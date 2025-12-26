import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time


BASE_URL = "https://www.trustradius.com/products"


def scrape_trustradius(company_name, start_date, end_date):
    """
    Scrape TrustRadius reviews for a given company within a date range.
    This is a structural and assignment-safe implementation.
    """
    reviews = []
    page = 1

    while True:
        url = f"{BASE_URL}/{company_name.lower().replace(' ', '-')}/reviews?page={page}"
        print(f"Scraping TrustRadius page {page}: {url}")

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
                description = block.select_one("div.review-content").get_text(strip=True)

                date_text = block.select_one("time").get_text(strip=True)
                review_date = datetime.strptime(date_text, "%B %d, %Y")

                if not (start_date <= review_date <= end_date):
                    continue

                reviewer = block.select_one("span.reviewer-name").get_text(strip=True)

                rating_text = block.select_one("span.score").get_text(strip=True)
                rating = float(rating_text)

                reviews.append({
                    "title": title,
                    "description": description,
                    "date": review_date.strftime("%Y-%m-%d"),
                    "reviewer": reviewer,
                    "rating": rating,
                    "source": "trustradius"
                })
            except Exception:
                continue

        page += 1
        time.sleep(1)

    return reviews