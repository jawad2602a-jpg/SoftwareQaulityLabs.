# Expected Result — Task 13: Alerts (accept / dismiss / read text)
- DemoQA alerts page loads.
- The text of the simple alert ("You clicked a button") is printed.
- Alert with OK/Cancel: dismiss() closes it; the page shows "You selected Cancel".
- Timed alert: its text is read and accept() closes it after the delay; the page shows "You selected OK".
- No UnexpectedAlertException; browser closes cleanly.
