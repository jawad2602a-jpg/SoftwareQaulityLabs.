"""Exercise 4 — Locate a Username Field (Lab 02).

1. Open a login page.
2. Locate the username field using three different locator strategies.
3. Print a short message after each successful lookup.
4. Close the browser.
Target used: the nextcloud-style demo login atTRY -- using GitHub login page.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://github.com/login")

# Strategy 1 — By.ID
field = driver.find_element(By.ID, "login_field")
print("Strategy 1 (By.ID) OK")

# Strategy 2 — By.NAME
field = driver.find_element(By.NAME, "login")
print("Strategy 2 (By.NAME) OK")

# Strategy 3 — By.XPATH
field = driver.find_element(By.XPATH, '//input[@name="login"]')
print("Strategy 3 (By.XPATH) OK")

driver.quit()
