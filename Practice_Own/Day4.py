from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/add_remove_elements/")
driver.maximize_window()
time.sleep(2)

# Step 1: Click Add Element 5 times
for i in range(5):
    driver.find_element(By.XPATH, "//button[contains(text(),'Add Element')]").click()
    time.sleep(1)

# Step 2: Verify that 5 delete buttons exist
delete_buttons = driver.find_elements(By.XPATH, "//button[@class='added-manually']")

if len(delete_buttons) == 5:
    print("Add was pressed 5 times 😊")
else:
    print("Something is wrong ❌")

# Step 3: Delete all 5 buttons
for btn in delete_buttons:
    btn.click()
    time.sleep(1)

# Step 4: Verify delete buttons are gone
remaining = driver.find_elements(By.XPATH, "//button[@class='added-manually']")

assert len(remaining) == 0, "Delete button still exists ❌"

print("All delete buttons removed successfully ✔")

driver.quit()
