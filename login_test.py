from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

# Initialize Chrome WebDriver
driver = webdriver.Chrome()
driver.maximize_window()

# Open local HTML file automatically (same folder as script)
current_dir = os.path.dirname(os.path.abspath(__file__))  # current folder
file_path = "file:///" + os.path.join(current_dir, "index.html").replace("\\", "/")
driver.get(file_path)
time.sleep(1)

print("Opened local login page successfully.")

# ---------- Positive Test Case ----------
print("\n1️⃣ Positive Test Case: Valid credentials")
driver.find_element(By.ID, "username").send_keys("admin")
driver.find_element(By.ID, "password").send_keys("admin123")
driver.find_element(By.ID, "loginBtn").click()
time.sleep(1)

message = driver.find_element(By.ID, "message").text
if message == "Login successful!":
    print("✅ Test Passed: Login successful message displayed.")
else:
    print("❌ Test Failed: Expected login success message.")

# ---------- Negative Test Case ----------
print("\n2️⃣ Negative Test Case: Invalid credentials")
driver.refresh()
time.sleep(1)
driver.find_element(By.ID, "username").send_keys("wrong")
driver.find_element(By.ID, "password").send_keys("user")
driver.find_element(By.ID, "loginBtn").click()
time.sleep(1)

message = driver.find_element(By.ID, "message").text
if message == "Invalid credentials.":
    print("✅ Test Passed: Invalid credentials message displayed.")
else:
    print("❌ Test Failed: Expected invalid credentials message.")

# ---------- Edge Test Case ----------
print("\n3️⃣ Edge Test Case: Empty fields")
driver.refresh()
time.sleep(1)
driver.find_element(By.ID, "loginBtn").click()
time.sleep(1)

message = driver.find_element(By.ID, "message").text
if message == "Please fill in all fields.":
    print("✅ Test Passed: Empty field validation working.")
else:
    print("❌ Test Failed: Expected empty field validation message.")

# Close browser
input("Press Enter to close the browser...")  # waits for you
driver.quit()
print("\nAll tests completed successfully!")
