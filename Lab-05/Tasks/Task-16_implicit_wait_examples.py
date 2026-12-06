"""Lab Task 16 — Implicit Waits (Lab 05).

Demonstrates the global implicit wait: Selenium re-tries
finding elements for the given time before raising
NoSuchElementException. Uses the-internet.herokuapp.com
dynamic loading page.
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)          # applies to every find_element call
driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
driver.maximize_window()

start = time.time()
driver.find_element(By.CSS_SELECTOR, "#start button").click()

# This element does not exist yet — implicit wait makes Selenium
# poll for it up to 5 seconds instead of failing immediately.
message = driver.find_element(By.ID, "finish").text
print("Message             :", message)
print("Time taken (approx) :", round(time.time() - start, 2), "seconds")

driver.quit()
