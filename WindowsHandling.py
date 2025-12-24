from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Windows.html")
driver.maximize_window()

# Parent Window
parent = driver.current_window_handle
print(parent)

driver.find_element(By.XPATH, "//a[@href='http://www.selenium.dev']").click()

# All Window

windows = driver.window_handles

# switch to child window
for win in windows:
    if win != parent:
        driver.switch_to.window(win)

# do action in child window
time.sleep(5)
driver.find_element(By.XPATH, "//span[contains(text(),'Downloads')]").click()
driver.close()
time.sleep(5)
driver.switch_to.window(parent)
driver.find_element(By.XPATH, "//a[@href='http://www.selenium.dev']").click()

# close current window

driver.quit()



