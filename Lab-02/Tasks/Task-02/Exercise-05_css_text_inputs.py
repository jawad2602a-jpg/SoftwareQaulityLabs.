"""Exercise 5 — Find Text Inputs with CSS Selector (Lab 02).

1. Open a page that contains a form.
2. Use a CSS selector to find all inputs of type 'text'.
3. Print the number of matches.
4. Print an identifying attribute (name) for each match.
5. Close the browser.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
print("Number of text inputs found:", len(inputs))

for i, field in enumerate(inputs, start=1):
    print(f"Text input {i}: name={field.get_attribute('name')!r}")

driver.quit()
