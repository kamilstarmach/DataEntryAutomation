import requests
from bs4 import BeautifulSoup

URL = "https://appbrewery.github.io/Zillow-Clone/"


def scrape_listings():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    listings = []

    prices = soup.select(".PropertyCardWrapper__StyledPriceLine")
    addresses = soup.select("address")
    links = soup.select(".StyledPropertyCardDataWrapper a")

    for i in range(len(prices)):
        listing = {
            "price": prices[i].get_text().split("+")[0],
            "address": addresses[i].get_text().strip(),
            "link": links[i]["href"]
        }

        listings.append(listing)

    return listings