from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demo.automationtesting.in/Register.html")

wait = WebDriverWait(driver, 10)

# First Name
driver.find_element(By.XPATH, "//input[@placeholder='First Name']").send_keys("Sayan")
time.sleep(1)

# Last Name
driver.find_element(By.XPATH, "//input[@placeholder='Last Name']").send_keys("Bhattacharya")
time.sleep(1)

# Address
driver.find_element(By.XPATH, "//textarea[@ng-model='Adress']").send_keys("Ramkrishnapally")
time.sleep(1)

# Email
driver.find_element(By.XPATH, "//input[@type='email']").send_keys("sayan3728@mailinator.com")
time.sleep(1)

# Phone
driver.find_element(By.XPATH, "//input[@type='tel']").send_keys("8937549828")
time.sleep(1)

# Gender
driver.find_element(By.XPATH, "//input[@value='Male']").click()
time.sleep(1)

# Hobby
driver.find_element(By.XPATH, "//label[contains(text(),'Movies')]").click()
time.sleep(1)

# ---------- LANGUAGES (IMPORTANT FIX) ----------
driver.find_element(By.ID, "msdd").click()

english = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//ul[contains(@class,'ui-autocomplete')]//a[text()='English']")
    )
)
english.click()
time.sleep(1)

# Skills
skills = Select(driver.find_element(By.ID, "Skills"))
skills.select_by_visible_text("Python")
time.sleep(1)

# Country
country = Select(driver.find_element(By.ID, "countries"))
country.select_by_visible_text("India")
time.sleep(1)

# Year
year = Select(driver.find_element(By.ID, "yearbox"))
year.select_by_visible_text("2000")
time.sleep(1)

# Month
month = Select(driver.find_element(By.XPATH, "//select[@placeholder='Month']"))
month.select_by_visible_text("June")
time.sleep(1)

# Day
day = Select(driver.find_element(By.ID, "daybox"))
day.select_by_visible_text("29")
time.sleep(1)
