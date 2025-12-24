from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")


RBM=driver.find_element(By.XPATH,'//input[@value="Male"]')
RBM.click()
time.sleep(5)


li=driver.find_elements(By.XPATH,'//input[@type="checkbox"]')
print(li)
for e in li:
    val=e.get_attribute('value')
    print(val)
    if val=="Movies":
        e.click()
time.sleep(5)