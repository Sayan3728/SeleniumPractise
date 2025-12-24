import webbrowser

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select


driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.find_element(By.XPATH,"//button[contains(text(),'Click for JS Alert')]").click()

time.sleep(2)
alert=driver.switch_to.alert
print(alert.text)
alert.accept()
time.sleep(2)
t=driver.find_element(By.XPATH,"//p[contains(text(),'You successfully clicked an alert')]")
print(t.text)
time.sleep(2)
driver.find_element(By.XPATH,"//button[contains(text(),'Click for JS Confirm')]").click()
print(alert.text)
alert.dismiss()
time.sleep(2)
t1=driver.find_element(By.XPATH,"//p[contains(text(),'You clicked: Cancel')]")
print(t1.text)
time.sleep(2)

driver.find_element(By.XPATH,"//button[contains(text(),'Click for JS Prompt')]").click()
alert.send_keys("Sayan")
time.sleep(2)
alert.accept()

t2=driver.find_element(By.XPATH,"//p[contains(text(),'You entered: Sayan')]")
print(t2.text)
time.sleep(2)

