"""Lab Task 21 — Timestamped screenshot on every test failure (Lab 06).

A unittest test class that saves a timestamped screenshot whenever
a test fails, then re-raises the assertion so unittest records
the failure.
"""
import unittest
import time
from selenium import webdriver


class TimestampedScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()

    def make_timestamped_name(self, prefix="failure"):
        stamp = time.strftime("%Y%m%d-%H%M%S")
        return f"../../Output/screenshots/{prefix}_{stamp}.png"

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            # INTENTIONAL failing assertion to demonstrate failure capture
            assert "Wikipedia" in self.driver.title, (
                "Expected 'Wikipedia' in title but got: " + self.driver.title
            )
        except AssertionError:
            path = self.make_timestamped_name()
            self.driver.save_screenshot(path)
            print("Failure screenshot saved:", path)
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
