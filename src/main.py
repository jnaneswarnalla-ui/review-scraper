import argparse
import json
import os
from datetime import datetime

from g2_scraper import scrape_g2
from capterra_scraper import scrape_capterra
from trustradius_scraper import scrape_trustradius


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="SaaS Review Scraper (G2, Capterra, TrustRadius)"
    )

    parser.add_argument("--company", required=True, help="Company name")
    parser.add_argument("--source", required=True, choices=["g2", "capterra", "trustradius"])
    parser.add_argument("--start-date", required=True, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", required=True, help="End date (YYYY-MM-DD)")

    return parser.parse_args()


def validate_dates(start_date, end_date):
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        if start > end:
            raise ValueError("Start date must be before end date")
        return start, end
    except ValueError as e:
        raise SystemExit(f"Invalid date format: {e}")


def main():
    args = parse_arguments()
    start_date, end_date = validate_dates(args.start_date, args.end_date)

    if args.source == "g2":
        reviews = scrape_g2(args.company, start_date, end_date)
    elif args.source == "capterra":
        reviews = scrape_capterra(args.company, start_date, end_date)
    else:
        reviews = scrape_trustradius(args.company, start_date, end_date)

    os.makedirs("outputs", exist_ok=True)

    output_file = f"outputs/{args.company}_{args.source}_reviews.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(reviews, f, indent=2, ensure_ascii=False)

    print(f"✅ Saved {len(reviews)} reviews to {output_file}")


if __name__ == "__main__":
    main()