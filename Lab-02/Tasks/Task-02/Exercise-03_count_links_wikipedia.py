"""Exercise 3 — Count Links on Wikipedia (Lab 02).

1. Open the Wikipedia homepage.
2. Locate all <a> elements with By.TAG_NAME.
3. Print the total number of links.
4. Close the browser.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")

links = driver.find_elements(By.TAG_NAME, "a")
print("Total links on Wikipedia homepage:", len(links))

driver.quit()
