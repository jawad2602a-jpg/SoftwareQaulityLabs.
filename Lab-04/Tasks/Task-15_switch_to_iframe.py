"""Lab Task 15 — Switch to Frames and Nested IFrames (Lab 04).

Switches into an iframe, interacts with elements inside it,
switches back to the main page, and also demonstrates nested
iframes using the sheet-o-mation / DemoQA pages.
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/frames")
driver.maximize_window()
time.sleep(2)

main_title = driver.find_element(By.TAG_NAME, "h1").text
print("Main page title     :", main_title)

# 1. Switch to iframe by id
driver.switch_to.frame("frame1")
heading = driver.find_element(By.ID, "sampleHeading").text
print("Inside frame1       :", heading)
driver.switch_to.default_content()

# 2. Switch to iframe by WebElement
frame2 = driver.find_element(By.XPATH, '//iframe[contains(@src,"frame2")]')
driver.switch_to.frame(frame2)
print("Inside frame2       :", driver.find_element(By.ID, "sampleHeading").text)
driver.switch_to.default_content()

# 3. Nested iframes on the nested-frames page
driver.get("https://demoqa.com/nested-frames")
time.sleep(2)
driver.switch_to.frame("frame1")            # outer frame
driver.switch_to.frame("frame0")            # inner (left) frame
print("Nested inner frame  :", driver.find_element(By.TAG_NAME, "body").text)
driver.switch_to.default_content()

driver.quit()
