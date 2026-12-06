"""Lab Task 20 — Capture a screenshot of only the header element (Lab 06).

Locates the page's header element and saves it as an image file.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

OUTPUT_PATH = "../../Output/screenshots/header_element.png"

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")
driver.maximize_window()

# Locate the header section of the page
header = driver.find_element(By.TAG_NAME, "header")
header.screenshot(OUTPUT_PATH)
print("Header screenshot saved:", OUTPUT_PATH)

driver.quit()
