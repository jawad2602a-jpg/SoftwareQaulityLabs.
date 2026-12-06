# Expected Result — Task 17: Explicit Waits
- Each WebDriverWait call succeeds within its timeout: the element becomes visible, becomes clickable, and the expected text appears.
- Console prints one confirmation per condition met. A condition that never occurs raises TimeoutException after the timeout instead of failing immediately.
