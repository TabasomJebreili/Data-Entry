import time
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import re


GOOGLE_FORM_LINK = "https://forms.gle/BLzw1u3kmhjb4Jqn9"
ZILLOW_WEBSITE = "https://appbrewery.github.io/Zillow-Clone/"

response = requests.get(ZILLOW_WEBSITE)
content = response.text

soup = BeautifulSoup(content, "html.parser")
list_of_prices_tag = soup.select("span[data-test='property-card-price']")
list_of_prices =[element.get_text().split("+")[0] for element in list_of_prices_tag]
final_list_of_prices = [element.split("/")[0] for element in list_of_prices]


address_tags = soup.select("address[data-test='property-card-addr']")
addresses = [element.get_text() for element in address_tags]
clear_addresses = [re.sub(r"\s+", " ", re.sub(r"\n,|", "", item)).strip() for item in addresses]


list_of_link_tags = soup.select('[data-test="property-card-link"]')
list_of_links = [element.get("href") for element in list_of_link_tags]


options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)

for each_property in range(len(clear_addresses)):
    driver.get(GOOGLE_FORM_LINK)
    time.sleep(3)
    page = driver.find_element(By.XPATH, value='/html/body/div')
    address_input = driver.find_element(By.XPATH, value="(//input[@type='text'])[1]")
    address_input.send_keys(clear_addresses[each_property])
    driver.execute_script("arguments[0].ScrollTop= arguments[0].ScrollHeight", page)
    time.sleep(2)
    price_input = driver.find_element(By.XPATH, value="(//input[@type='text'])[2]")
    price_input.send_keys(final_list_of_prices[each_property])
    link_input = driver.find_element(By.XPATH, value="(//input[@type='text'])[3]")
    link_input.send_keys(list_of_links[each_property])
    send_button = driver.find_element(By.CSS_SELECTOR, value='div[aria-label="Submit"]')
    send_button.click()
    time.sleep(2)

driver.quit()




