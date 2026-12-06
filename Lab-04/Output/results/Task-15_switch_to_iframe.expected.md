# Expected Result — Task 15: Switch to Frames and Nested IFrames
- Switching into the iframe works; elements inside (e.g. header text) are found and their text printed.
- switch_to.default_content() returns to the main page successfully.
- Nested iframes (frame -> inner frame) both activate and the innermost element is found; parent-frame switches are chained correctly.
- No NoSuchFrameException; browser closes cleanly.
