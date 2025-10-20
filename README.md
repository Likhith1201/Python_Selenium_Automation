# Python Test Automation Using Selenium - Local Login Page

## Author
**Likhith Pullela**

---

## Project Overview
This project demonstrates **Selenium Python automation** on a simple **local login page**.  
The login page validates:
- Positive case: correct credentials (`admin/admin123`)
- Negative case: invalid credentials
- Edge case: empty fields

The page is styled with CSS for a neat and professional look.

---

## Folder Structure

Python_Selenium_Automation/
├── index.html # Local login page
├── login_test.py # Selenium automation script
├── README.md # Project description
├── screenshots/ # Screenshots of test execution


---

## How to Run

 Make sure Python and pip are installed.
 Install Selenium:

   - pip install selenium

Download ChromeDriver (matching your Chrome version) and place it in this folder.
Run the test:

   - python login_test.py

Chrome will open the local login page and execute all test cases.
Observe pass/fail results in the console.

Screenshots are located in the screenshots folder. They show:
  - Browser executing tests
  - Test results in console

Technologies Used:

- Python 3.x
- Selenium WebDriver
- HTML/CSS (local login page)
- Google Chrome

