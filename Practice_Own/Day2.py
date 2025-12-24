from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver=webdriver.Chrome()

driver.get("https://www.amazon.in")

wait=WebDriverWait(driver,5)
e=wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Search Amazon.in']"))).send_keys("Laptop")
print(e)

time.sleep(6)
l=driver.find_elements(By.XPATH,"//div[@class='left-pane-results-container']")[:5]
print(l)
for e in l:
    print(e.text)