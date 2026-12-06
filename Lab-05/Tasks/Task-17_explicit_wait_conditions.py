"""Lab Task 17 — Explicit Waits (WebDriverWait + expected_conditions) (Lab 05).

Uses WebDriverWait with different expected conditions:
element visibility, element clickability, and text presence.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# 1. Click the start button when it is clickable
start_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button")))
start_btn.click()

# 2. Wait until the hidden 'finish' element is visible, then read its text
finish = wait.until(EC.visibility_of_element_located((By.ID, "finish")))
print("Message             :", finish.text)

# 3. Wait until a specific text appears in the element
wait.until(EC.text_to_be_present_in_element((By.ID, "finish"), "Hello"))
print("Text verified       : Hello World! is present")

driver.quit()
