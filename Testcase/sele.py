from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time

# Initialize WebDriver
driver = webdriver.Chrome()
driver.maximize_window()

# 1️⃣ Go to the website
driver.get("https://temple-tourism-test-frontend.vercel.app/")

wait = WebDriverWait(driver, 20)

# 2️⃣ Home → Book Now
home_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Home")))
home_link.click()

book_now_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Book Now')]")))
book_now_button.click()

# 3️⃣ Select Date
wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(),'DD/MM/YYYY')]"))).click()
driver.find_element(By.XPATH, "//input[@aria-label='Day']").send_keys("31")
driver.find_element(By.XPATH, "//input[@aria-label='Month']").send_keys("12")
driver.find_element(By.XPATH, "//input[@aria-label='Year']").send_keys("2025")

driver.find_element(By.XPATH, "//button[contains(., 'Book Now')]").click()

# 4️⃣ Seat Selection
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'View Seats')]"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//label[contains(., '15')]"))).click()
driver.find_element(By.XPATH, "//*[text()='16']").click()

# 5️⃣ Passenger Info
wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Your Mobile Number *']"))).send_keys("8124601242")
driver.find_element(By.XPATH, "//input[@placeholder='Enter Your Email']").send_keys("dhineshkumar3797@gmail.com")

Select(driver.find_element(By.NAME, "proof")).select_by_value("aadhar")

driver.find_element(By.XPATH, "//input[@placeholder='Enter Your ID Proof Number *']").send_keys("789456123546")

time.sleep(2)

# ⚙️ Enter Names
name_fields = driver.find_elements(By.XPATH, "//input[contains(@placeholder,'Enter Your Name')]")
if len(name_fields) >= 1:
    name_fields[0].send_keys("Test One")
if len(name_fields) >= 2:
    name_fields[1].send_keys("Test Two")

# ⚙️ Enter Ages
age_fields = driver.find_elements(By.XPATH, "//input[contains(@placeholder,'Enter Your Age')]")
if len(age_fields) >= 1:
    age_fields[0].send_keys("56")
if len(age_fields) >= 2:
    age_fields[1].send_keys("23")

# ⚙️ Gender dropdowns
gender_dropdowns = driver.find_elements(By.TAG_NAME, "select")
if len(gender_dropdowns) >= 2:
    Select(gender_dropdowns[0]).select_by_value("male")
    Select(gender_dropdowns[1]).select_by_value("female")

# ✅ Agree to terms
driver.find_element(By.CSS_SELECTOR, ".terms-container > input").click()

# ✅ Confirm booking
driver.find_element(By.XPATH, "//button[contains(., 'Confirm Booking')]").click()

time.sleep(90)

# ⚙️ Sidebar click
sidebar_label = driver.find_element(By.XPATH, "//*[@id='nav-sidebar']/div[1]/label[5]/div/div")
driver.execute_script("arguments[0].click();", sidebar_label)

time.sleep(4)

# ⚙️ Another form label click
final_label = driver.find_element(By.XPATH, "//*[@id='main-stack-container']/div/div/div/div/div[2]/div/div/form/div/label[2]/div")
driver.execute_script("arguments[0].click();", final_label)

time.sleep(90)

# ✅ Close browser
driver.quit()
