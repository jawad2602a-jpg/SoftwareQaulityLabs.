"""Lab Task 23 — Phone Number Field Must Not Accept Letters (Lab 07).

Enter alphabetical characters into the DemoQA mobile-number
field and verify the field's value / validation behaviour.
The field is type=tel with a pattern of 10 digits.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

phone = driver.find_element(By.ID, "userNumber")

alphabetical_inputs = ["abcdefghij", "abc123", "Ali Khan"]

for value in alphabetical_inputs:
    phone.clear()
    phone.send_keys(value)
    stored = phone.get_attribute("value")
    print(f"Typed: {value!r} -> Field value: {stored!r} -> "
          f"Accepted: {'YES' if stored else 'NO'}")

# Also check the browser's native validation after typing letters
phone.clear()
phone.send_keys("abcdefghij")
submit_btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
submit_btn.click()
time.sleep(1)
msg = phone.get_attribute("validationMessage")
print("validationMessage:", msg)

driver.quit()
