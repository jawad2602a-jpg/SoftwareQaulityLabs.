"""Lab Task 13 — Alerts: accept, dismiss, and read text (Lab 04).

Opens the DemoQA alerts page, reads the text of each alert,
and handles them with accept() / dismiss().
"""
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()
time.sleep(2)

# 1. Simple alert — read text, then accept (OK)
driver.find_element("id", "alertButton").click()
time.sleep(1)
simple_alert = driver.switch_to.alert
print("Simple alert text   :", simple_alert.text)
simple_alert.accept()
time.sleep(1)

# 2. Confirmation alert — read text, then dismiss (Cancel)
driver.find_element("id", "confirmButton").click()
time.sleep(1)
confirm_alert = driver.switch_to.alert
print("Confirm alert text  :", confirm_alert.text)
confirm_alert.dismiss()
time.sleep(1)
result = driver.find_element("id", "confirmResult").text
print("Result after dismiss:", result)

time.sleep(1)
driver.quit()
