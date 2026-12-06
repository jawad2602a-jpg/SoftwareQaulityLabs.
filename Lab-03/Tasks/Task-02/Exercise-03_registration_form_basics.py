"""Exercise 3 — Registration Form Basics (Lab 03).

Open the DemoQA practice form. Fill first name, last name, and
email. Select a gender option and enter a mobile number.
Verify the entered values before closing the browser.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

first = driver.find_element(By.ID, "firstName")
last = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")

first.send_keys("Ali")
last.send_keys("Khan")
email.send_keys("ali.khan@example.com")
driver.find_element(By.XPATH, "//label[.='Male']").click()
mobile.send_keys("03001234567")

# Verify entered values
print("First name :", first.get_attribute("value"))
print("Last name  :", last.get_attribute("value"))
print("Email      :", email.get_attribute("value"))
print("Mobile     :", mobile.get_attribute("value"))

time.sleep(2)
driver.quit()
