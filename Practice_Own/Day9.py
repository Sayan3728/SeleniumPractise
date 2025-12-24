from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.get("https://www.webdriveruniversity.com/")

driver.maximize_window()
parent = driver.current_window_handle

# Click first link
driver.find_element(By.XPATH, "//a[@href='Contact-Us/contactus.html']").click()

# Click second link
driver.find_element(By.XPATH, "//a[@href='Login-Portal/index.html']").click()

time.sleep(2)

windows = driver.window_handles

# windows[0] -> parent
# windows[1] -> first child
# windows[2] -> second child

# Switch directly to SECOND child window
driver.switch_to.window(windows[2])
print("Second Child Title:", driver.title)

# Close second child
driver.close()

# Switch back to parent
driver.switch_to.window(windows[0])
