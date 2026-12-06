"""Lab Task 14 — Prompt Alert: type input and accept (Lab 04).

Triggers a JavaScript prompt alert on DemoQA, sends text into
it, accepts it, and verifies the response shown on the page.
"""
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()
time.sleep(2)

# Trigger the prompt alert (needs a JS click because of the ad blocker)
prompt_btn = driver.find_element("id", "promtButton")
driver.execute_script("arguments[0].click();", prompt_btn)
time.sleep(1)

prompt_alert = driver.switch_to.alert
print("Prompt alert text   :", prompt_alert.text)

name = "Ali Khan"
prompt_alert.send_keys(name)
prompt_alert.accept()
time.sleep(1)

result = driver.find_element("id", "promptResult").text
print("Result shown on page:", result)
print("Input echoed        :", name in result)

time.sleep(1)
driver.quit()
