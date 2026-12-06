"""Exercise 4 — Browser History (Lab 01).

1. Launch Chrome.
2. Open three web pages in sequence.
3. Use back() twice, print the current title.
4. Use forward() once, print the current title again.
5. Close the browser.
"""
import time
from selenium import webdriver

driver = webdriver.Chrome()

pages = [
    "https://www.wikipedia.org",
    "https://www.python.org",
    "https://www.google.com",
]

for page in pages:
    driver.get(page)
    print("Opened:", driver.title)
    time.sleep(2)

# Back twice: Google -> Python.org -> Wikipedia
driver.back()
driver.back()
print("After Back x2:", driver.title)

# Forward once: Wikipedia -> Python.org
driver.forward()
print("After Forward:", driver.title)

driver.quit()
