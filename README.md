# Fake Python Jobs Scraper

Scrape Python-related job listings from the [Fake Python Jobs site](https://realpython.github.io/fake-jobs/) and save them to `job.csv`.

The CSV contains the job title, company name, location, and job detail page URL. Missing company names, locations, or links are saved as empty fields; listings without a title or without "Python" in the title are skipped.

## Run

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the scraper from this directory:

```bash
python project.py
```

The output file is written next to `project.py`, regardless of the current working directory.
https://github.com/roshike-lab/-job-listings-from-the-Fake-Python-Jobs-site/blob/main/project.py
https://realpython.github.io/fake-jobs/
