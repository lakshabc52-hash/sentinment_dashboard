# AI-Powered Sentiment Analysis Dashboard

## Project Description

This project is a Flask-based web application that scrapes reviews from a Trustpilot product/company page, performs sentiment analysis using the VADER model from NLTK, and visualizes the sentiment distribution using Plotly.

## Features

* Scrape up to 50 reviews from a Trustpilot page
* Sentiment analysis using VADER (Positive / Negative / Neutral)
* Flask web interface for submitting URLs and viewing results
* Plotly bar chart of sentiment distribution
* Plotly pie chart of sentiment distribution
* Error handling for invalid URLs, unsupported sites, and failed scrapes

## Technologies Used

* Python
* Flask
* Selenium
* webdriver-manager
* NLTK (VADER)
* Plotly

## Requirements

* Python 3.8+
* Google Chrome installed on the machine running the app
  (webdriver-manager automatically installs the matching ChromeDriver, but not Chrome itself)

## Supported Sites

Currently, only **Trustpilot** product/company review pages are supported.
Submitting a URL from another site (e.g. Amazon, Yelp) will return an
"Unsupported site" error rather than scraping it.

## Run Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

## Limitations

* Scraping relies on Trustpilot's current page structure (CSS selectors). If Trustpilot changes their frontend, the scraper may return zero reviews until the selectors are updated.
* VADER is a lexicon-based sentiment model — it handles short, informal review text well but can misjudge sarcasm, mixed sentiment within a single review, or domain-specific phrasing.
* Only Trustpilot is currently supported; extending to other review sites (Amazon, Yelp, Google Reviews) would require adding a new scraper module under `scrapers/`.
* Running the scraper requires a working Chrome installation on the host machine, since it uses Selenium browser automation rather than lightweight HTTP requests.

## Project Structure

```
Sentiment Dashboard/
│
├── app.py
├── scraper.py
├── sentiment.py
├── requirements.txt
│
├── scrapers/
│   └── trustpilot.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```
