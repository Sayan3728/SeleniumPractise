from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Alerts.html")
driver.find_element(By.ID,'OKTab').click()

time.sleep(2)

#ok - accept

driver.switch_to.alert.accept()

# confrimation

driver.find_element(By.XPATH,"//a[@href='#CancelTab']").click()

time.sleep(4)
driver.find_element(By.XPATH,"//button[@class='btn btn-primary']").click()

time.sleep(2)

#ok - cancel
driver.switch_to.alert.dismiss()

time.sleep(4)

driver.find_element(By.XPATH,"//a[@href='#Textbox']").click()

driver.find_element(By.ID,'Textbox').click()
time.sleep(2)
tx = driver.switch_to.alert.text
print(tx)
driver.switch_to.alert.send_keys("Test")
time.sleep(5)
driver.switch_to.alert.dismiss()
time.sleep(2)
driver.quit()

