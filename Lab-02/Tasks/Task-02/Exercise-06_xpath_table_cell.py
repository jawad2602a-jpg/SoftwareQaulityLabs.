"""Exercise 6 — Locate a Table Cell with XPath (Lab 02).

1. Open a web page containing an HTML table.
2. Locate the 2nd <td> inside the 3rd <tr> with XPath.
3. Print the cell's text.
4. Close the browser.
Target: W3Schools HTML tables demo hosted on tryit page is not directly
scriptable, so we use the local demo table markup via a data: URL-free
approach — python.org schedule page. Instead, use a stable example:
https://www.w3schools.com/tags/tag_td.asp (contains a table).
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")

# 2nd <td> inside the 3rd <tr> of the customers table
cell = driver.find_element(
    By.XPATH, "//table[@id='customers']/tbody/tr[3]/td[2]"
)
print("Table cell text:", cell.text)

driver.quit()
