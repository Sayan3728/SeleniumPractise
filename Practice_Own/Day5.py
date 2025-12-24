import webbrowser

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select


driver=webdriver.Chrome()

driver.get("https://www.google.com")
driver.find_element(By.XPATH,"//textarea[@class='gLFyf']").send_keys("Selenium Python")
time.sleep(7)
li=driver.find_elements(By.XPATH,"//div[@class='OBMEnb']/child::ul[@role='listbox']/child::li")
print(li[0].text)