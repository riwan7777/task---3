# Task 3 - News Scraper

## Objective:
To build a Python script that collects the top 10 latest news headlines from the BBC homepage and saves them to a text file.

## Tools Used:
- Python
- requests
- BeautifulSoup

## How It Works:
1. Sends an HTTP request to the BBC homepage: https://www.bbc.co.uk/
2. Extracts text from <h2> and <h3> tags (which contain headlines).
3. Selects the first 10 unique headlines.
4. Saves them to a file named `headlines.txt`.

## How to Run:
```bash
pip install requests beautifulsoup4
python news_scraper.py
