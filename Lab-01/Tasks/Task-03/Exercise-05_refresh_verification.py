"""Exercise 5 — Refresh Verification (Lab 01).

1. Launch Chrome and open a website.
2. Store the title before refresh.
3. Refresh the page.
4. Store the title again.
5. Compare and print whether the title stayed the same.
6. Close the browser.
"""
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")
title_before = driver.title
print("Title BEFORE refresh:", title_before)

driver.refresh()

title_after = driver.title
print("Title AFTER refresh :", title_after)

if title_before == title_after:
    print("RESULT: Title remained the SAME after refresh.")
else:
    print("RESULT: Title CHANGED after refresh.")

driver.quit()
