"""Example 1 — Text Input, Clear, and Submit (Lab 03).

Combines Lab 01 navigation with Lab 02 locating: opens Google,
types a query, clears it, types another, and presses Enter.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")

search = driver.find_element(By.NAME, "q")
search.send_keys("Selenium WebDriver tutorial")
time.sleep(1)

search.clear()
search.send_keys("Software Quality Engineering")
search.send_keys(Keys.RETURN)
time.sleep(2)

print("Results page title:", driver.title)

driver.quit()
