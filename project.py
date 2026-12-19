import csv
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


JOBS_URL = "https://realpython.github.io/fake-jobs/"
OUTPUT_FILE = Path(__file__).with_name("job.csv")
FIELDNAMES = ["job_title", "company_name", "location", "job_url"]


def get_html():
    response = requests.get(JOBS_URL, timeout=10)
    response.raise_for_status()
    return response.text


def get_text(card, selector):
    element = card.select_one(selector)
    return element.get_text(" ", strip=True) if element else ""


def scrape_jobs(html):
    soup = BeautifulSoup(html, "html.parser")
    jobs = []

    for card in soup.select("div.card-content"):
        job_title = get_text(card, "h2.title.is-5")
        if not job_title or "python" not in job_title.casefold():
            continue

        company_name = get_text(card, "h3.company")
        location = get_text(card, "p.location")

        card_container = card.find_parent(class_="card")
        apply_link = None
        if card_container:
            for link in card_container.select(".card-footer a[href]"):
                if link.get_text(" ", strip=True).casefold() == "apply":
                    apply_link = link
                    break

        job_url = urljoin(JOBS_URL, apply_link["href"]) if apply_link else ""

        jobs.append(
            {
                "job_title": job_title,
                "company_name": company_name,
                "location": location,
                "job_url": job_url,
            }
        )

    return jobs


def write_jobs(jobs):
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(jobs)


def main():
    jobs = scrape_jobs(get_html())
    write_jobs(jobs)
    print(f"Saved {len(jobs)} Python-related jobs to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
