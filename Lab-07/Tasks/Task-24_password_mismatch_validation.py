"""Lab Task 24 — Password Confirmation Mismatch Validation (Lab 07).

Enter mismatched passwords and verify the error. The DemoQA
practice form has no password fields, so this task uses a local
HTML fixture (built with a data URL) representing a registration
form with Password + Confirm Password fields and custom
validation logic, demonstrating the mismatch workflow.
"""
import urllib.parse
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

HTML = """
<html><head><title>Password Mismatch Test</title></head><body>
<form onsubmit="event.preventDefault();
  var e = document.getElementById('error');
  var p = document.getElementById('pwd').value;
  var c = document.getElementById('cpwd').value;
  e.textContent = (p === c) ? 'Passwords match - form submitted'
                             : 'Error: Passwords do not match!';">
  <input type="password" id="pwd" placeholder="Password"><br>
  <input type="password" id="cpwd" placeholder="Confirm Password"><br>
  <button type="submit" id="submit">Register</button>
  <p id="error" style="color:red"></p>
</form></body></html>
"""

driver = webdriver.Chrome()
driver.get("data:text/html," + urllib.parse.quote(HTML))

pwd = driver.find_element(By.ID, "pwd")
cpwd = driver.find_element(By.ID, "cpwd")
submit = driver.find_element(By.ID, "submit")
error = driver.find_element(By.ID, "error")

test_cases = [("pass123", "pass124"), ("abc", "xyz"), ("pass123", "pass123")]

for p, c in test_cases:
    pwd.clear(); pwd.send_keys(p)
    cpwd.clear(); cpwd.send_keys(c)
    submit.click()
    time.sleep(0.5)
    print(f"Password: {p!r}, Confirm: {c!r} -> {error.text}")

time.sleep(2)
driver.quit()
