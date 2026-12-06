"""Example 2 — Checkboxes and Radio Buttons (Lab 03).

Locates a checkbox, verifies its state with is_selected() before
and after clicking, and selects a radio option the same way.

Targets the local-demo friendly https://www.seleniumeasy.com style
page — using DemoQA practice form elements.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# ---- Checkbox ----
# DemoQA practice form has sports-like checkboxes inside the
# "Hobbies" area rendered as labels; work through the label input.
hobby_checkbox = driver.find_element(
    By.XPATH, "//label[contains(text(),'Sports')]"
)
print("Before click, selected:", hobby_checkbox.is_selected())
hobby_checkbox.click()
time.sleep(1)
print("After click, selected :", hobby_checkbox.is_selected())

# ---- Radio button ----
gender_female = driver.find_element(
    By.XPATH, "//label[contains(text(),'Female')]"
)
gender_female.click()
time.sleep(1)
print("Female radio selected :", gender_female.is_selected())
gender_male = driver.find_element(By.XPATH, "//label[.='Male']")
print("Other radio (Male) selected:", gender_male.is_selected())

driver.quit()
