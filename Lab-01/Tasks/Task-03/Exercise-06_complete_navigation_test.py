"""Exercise 6 — Complete Navigation Test (Lab 01).

1. Launch Chrome and maximize the window.
2. Open website 1, print title + URL.
3. Navigate to website 2, print title + URL.
4. back() -> print title.
5. forward() -> print title.
6. refresh() -> print title again.
7. Close the browser.
"""
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

# Website 1
driver.get("https://www.google.com")
print("Site 1 Title:", driver.title)
print("Site 1 URL  :", driver.current_url)
time.sleep(2)

# Website 2
driver.get("https://www.wikipedia.org")
print("Site 2 Title:", driver.title)
print("Site 2 URL  :", driver.current_url)
time.sleep(2)

# Back -> Google
driver.back()
print("After Back   :", driver.title)

# Forward -> Wikipedia
driver.forward()
print("After Forward:", driver.title)

# Refresh
driver.refresh()
print("After Refresh:", driver.title)
time.sleep(2)

driver.quit()
