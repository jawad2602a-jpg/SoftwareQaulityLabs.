"""Exercise 6 — Dropdown Selection (Lab 03).

Locate a standard HTML <select> dropdown and select options by
visible text, index, and value, printing the selected option
after each action.
Target: the classic state/city dropdowns are custom widgets on
DemoQA, so this uses a standard Select-compatible page
(https://www.w3schools.com/tags/tryit is not direct; using
https://demoqa.com/select-menu 'Select Value' standard dropdown).
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://demoqa.com/select-menu")
time.sleep(2)

standard_select = driver.find_element(By.ID, "oldSelectMenu")
select = Select(standard_select)

# 1. By visible text
select.select_by_visible_text("Blue")
print("After visible-text :", select.first_selected_option.text)

# 2. By index
select.select_by_index(3)
print("After index        :", select.first_selected_option.text)

# 3. By value
select.select_by_value("7")
print("After value        :", select.first_selected_option.text)

time.sleep(1)
driver.quit()
