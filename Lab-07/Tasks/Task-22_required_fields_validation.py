"""Lab Task 22 — Required Field Validation (Lab 07).

Test the DemoQA registration form with all required fields
empty and inspect the first-name field's border color after
an attempted submission.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# Attempt to submit without filling required fields
submit_btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
submit_btn.click()
time.sleep(1)

# Inspect the first-name field's border color
first_name = driver.find_element(By.ID, "firstName")
border_color = first_name.value_of_css_property("border-color")
print("Border color (should be red-ish):", border_color)

driver.quit()
