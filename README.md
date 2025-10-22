# Zillow Data Scraper & Google Form Bot

![Animation.gif](Animation.gif)

A Python project that scrapes rental listing data (addresses, prices, links) from a sample Zillow clone site and automatically submits each entry to a Google Form using Selenium.

---

## Features

- Scrapes property addresses, prices, and links using BeautifulSoup
- Automates data entry into a Google Form with Selenium
- Fully automatic and easy to adapt for similar data-collection tasks
- 100% for educational and learning purposes

## Setup

1. Install dependencies:
    ```bash
    pip install requests beautifulsoup4 selenium
    ```
2. Download [ChromeDriver](https://chromedriver.chromium.org/downloads) and make sure it's in your PATH
3. Set your Google Form link in the script (`GOOGLE_FORM_LINK`)
4. Run:
    ```bash
    python main.py
    ```

## Notes

- Scrapes data from a public sample site ([App Brewery Zillow Clone](https://appbrewery.github.io/Zillow-Clone/))
- No personal or sensitive information is used in this project
- For best results, use a fresh or test Google Form

---

**Practice web scraping, data automation, and browser control all in one project!**
