# Software Quality Engineering (SQE) — Lab Submissions

Student lab work for **Software Quality Engineering** (Instructor: Hassan Raza),
Sindh Madressatul Islam University.

## Course / Tooling
- **Language:** Python 3
- **Automation Tool:** Selenium WebDriver
- **Browser:** Google Chrome

## Install Selenium
```bash
python -m pip install -U selenium
python -c "import selenium; print(selenium.__version__)"
```

## Folder Structure
```
Software-Quality-Engineering-Labs/
├── README.md
├── Lab-01/            # Launch Browser & Navigate URLs
│   ├── Tasks/         # Task-01 .. Task-03 (Python programs)
│   └── Output/        # screenshots/ and results/
├── Lab-02/            # Locating Web Elements
│   ├── Tasks/         # Task-01, Task-02
│   └── Output/
├── Lab-03/            # Interacting with Form Elements
│   ├── Tasks/
│   └── Output/
├── Lab-04/            # Working with Alerts, Pop-ups & Frames
├── Lab-05/            # Synchronization / Waits (Implicit, Explicit, Fluent)
├── Lab-06/            # Taking Screenshots
└── Lab-07/            # Form Validation using Selenium
```

## Labs Covered
| Lab | Topic | Key APIs |
|-----|-------|----------|
| 01 | Launch Browser & Navigate URLs | `get()`, `title`, `current_url`, `back()`, `forward()`, `refresh()`, `quit()` |
| 02 | Locating Web Elements | ID, Name, Class, Tag, LinkText, PartialLinkText, CSS Selector, XPath |
| 03 | Interacting with Form Elements | `send_keys()`, `clear()`, `click()`, `is_selected()`, `Select` |
| 04 | Alerts, Pop-ups & Frames | `switch_to.alert`, `accept()`, `dismiss()`, `send_keys()`, `switch_to.frame()`, `default_content()` |
| 05 | Synchronization / Waits | `implicitly_wait()`, `WebDriverWait`, `expected_conditions`, FluentWait (polling + ignored exceptions) |
| 06 | Taking Screenshots | `save_screenshot()`, element screenshots, unittest failure screenshots |
| 07 | Form Validation | Required fields, invalid email input, `validationMessage`, CSS border-color |

## How to Run
Each Task folder contains standalone `.py` scripts:
```bash
python Lab-01/Tasks/Task-03/Exercise-03_three_websites.py
```
Results files live in each lab's `Output/results/`, screenshots in `Output/screenshots/`.
