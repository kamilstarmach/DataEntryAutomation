# Day 53 – Data Entry Job Automation

This project is part of the **100 Days of Code: Python Bootcamp**.

The goal of this project was to automate a repetitive data entry task using **web scraping and browser automation**.

## Project Overview

The script automatically:

1. Scrapes property listings from a Zillow clone website.
2. Extracts:
   - property price
   - address
   - link to the listing
3. Automatically fills this data into a **Google Form** using Selenium.

This simulates a real-world scenario where data from websites needs to be collected and submitted into a database or form.

## Technologies Used

- Python
- BeautifulSoup (Web Scraping)
- Requests
- Selenium (Browser Automation)

## How It Works

1. `scraper.py`
   - Sends a request to the Zillow clone website
   - Parses the HTML using BeautifulSoup
   - Extracts property data

2. `form_filler.py`
   - Opens the Google Form with Selenium
   - Automatically fills out the form fields
   - Submits the data for each listing

3. `main.py`
   - Runs the scraping script
   - Passes the collected data to the form automation script

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/day53-data-entry-automation.git
cd day53-data-entry-automation

Install dependencies:

pip install -r requirements.txt
Usage

Create your own Google Form with fields:

Address

Price

Link

Copy the form URL.

Replace the FORM_URL inside main.py.

Run the script:

python main.py

The bot will automatically submit the scraped listings to your Google Form.

What I Learned

How to combine web scraping and browser automation

How to extract structured data from websites

How to automate repetitive tasks with Python

Practical usage of Selenium and BeautifulSoup together