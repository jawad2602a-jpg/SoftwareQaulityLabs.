"""Lab Task 18 — Fluent Waits (custom polling and ignored exceptions) (Lab 05).

A FluentWait is like an explicit wait but with a custom polling
interval and a list of exceptions to ignore while waiting.
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR, "#start button").click()

# Fluent wait: up to 10s, poll every 500ms, ignore NoSuchElement
wait = WebDriverWait(
    driver,
    timeout=10,
    poll_frequency=0.5,
    ignored_exceptions=[NoSuchElementException],
)

start = time.time()


def element_displayed(d):
    el = d.find_element(By.ID, "finish")
    return el if el.is_displayed() else False


message_el = wait.until(element_displayed)
print("Message             :", message_el.text)
print("Total wait (approx) :", round(time.time() - start, 2), "seconds")

driver.quit()
