"""Example 2 — XPath Expressions (Lab 02).

Demonstrates relative XPath, XPath with text(), contains(),
and parent-child relationships.
Note: target page/locators may need adjusting if markup changes.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Absolute XPath (fragile — avoid in real tests)
# /html/body/div[1]/form/input

# Relative XPath (preferred)
elem = driver.find_element(By.XPATH, '//input[@id="fname"]')
print("Relative XPath found:", elem.get_attribute("name"))

# XPath with contains()
link2 = driver.find_element(By.XPATH, "//a[contains(text(),'Learn HTML')]")
print("XPath contains() found:", link2.text)

driver.quit()
