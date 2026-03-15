import time
from selenium import webdriver
from selenium.webdriver.common.by import By


def fill_form(listings, form_url):

    driver = webdriver.Chrome()

    for listing in listings:

        driver.get(form_url)

        time.sleep(2)

        address = driver.find_element(By.XPATH,
        '//input[@type="text"]')

        price = driver.find_elements(By.XPATH,
        '//input[@type="text"]')[1]

        link = driver.find_elements(By.XPATH,
        '//input[@type="text"]')[2]

        address.send_keys(listing["address"])
        price.send_keys(listing["price"])
        link.send_keys(listing["link"])

        submit = driver.find_element(By.XPATH,
        '//span[text()="Submit"]')

        submit.click()

        time.sleep(2)

    driver.quit()