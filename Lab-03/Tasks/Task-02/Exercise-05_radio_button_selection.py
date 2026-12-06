"""Exercise 5 — Radio Button Selection (Lab 03).

Select one gender radio option, verify its state, then select
another option and observe that only one option in the group
remains selected.
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

male = driver.find_element(By.XPATH, "//label[.='Male']")
female = driver.find_element(By.XPATH, "//label[.='Female']")

male.click()
print("Male selected   :", male.is_selected())
print("Female selected :", female.is_selected())

female.click()
print("-- After selecting Female --")
print("Male selected   :", male.is_selected())
print("Female selected :", female.is_selected())

driver.quit()
