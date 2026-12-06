"""Lab Task 19 — Save a screenshot for three different websites (Lab 06).

Navigates to three websites and saves one screenshot per site
into the Lab-06 Output/screenshots folder.
"""
import time
from selenium import webdriver

OUTPUT_DIR = "../../Output/screenshots"

driver = webdriver.Chrome()

sites = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "google": "https://www.google.com",
}

for name, url in sites.items():
    driver.get(url)
    driver.maximize_window()
    time.sleep(2)
    path = f"{OUTPUT_DIR}/{name}_screenshot.png"
    driver.save_screenshot(path)
    print(f"Screenshot saved: {path}")

driver.quit()
