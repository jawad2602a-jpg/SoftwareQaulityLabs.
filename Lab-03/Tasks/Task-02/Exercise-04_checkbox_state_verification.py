"""Exercise 4 — Checkbox State Verification (Lab 03).

Record a checkbox's initial state with is_selected(), click it,
verify the new state, click again, verify it returns to the
original state. Do not assume the initial state.
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

checkbox = driver.find_element(By.XPATH, "//label[contains(text(),'Sports')]")

initial = checkbox.is_selected()
print("Initial state      :", initial)

checkbox.click()
after_first = checkbox.is_selected()
print("After first click  :", after_first)

checkbox.click()
after_second = checkbox.is_selected()
print("After second click :", after_second)

print("Returned to original state:", initial == after_second)

driver.quit()
