"""Exercise 3 — Three Website Navigation (Lab 01).

1. Launch Chrome using Selenium.
2. Open three different websites.
3. Print title + current URL of each.
4. Go back twice and print the current page title.
5. Go forward once and print the current page title.
6. Close the browser.
"""
import time
from selenium import webdriver

driver = webdriver.Chrome()

websites = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org",
]

for url in websites:
    driver.get(url)
    print("Website:", url)
    print("  Title:", driver.title)
    print("  URL   :", driver.current_url)
    time.sleep(2)

# Go back twice (Python.org -> Wikipedia -> Google)
driver.back()
driver.back()
print("After Back x2 -> Title:", driver.title)

# Go forward once (Google -> Wikipedia)
driver.forward()
print("After Forward -> Title:", driver.title)

driver.quit()
