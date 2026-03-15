from scrapper import scrape_listings
from form_filler import fill_form

FORM_URL = "YOUR_GOOGLE_FORM_URL"

def main():
    print("Scraping listings...")
    listings = scrape_listings()

    print(f"Found {len(listings)} listings")

    print("Sending data to Google Form...")
    fill_form(listings, FORM_URL)

    print("Done!")

if __name__ == "__main__":
    main()