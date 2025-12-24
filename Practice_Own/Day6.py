import webbrowser

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://opensource-demo.orangehrmlive.com/")
time.sleep(3)
driver.find_element(By.XPATH,"//input[@name='username']").send_keys("Admin")
time.sleep(3)
driver.find_element(By.XPATH,"//input[@name='password']").send_keys("admin123")
time.sleep(3)

driver.find_element(By.XPATH,"//button[@class='oxd-button oxd-button--medium oxd-button--main orangehrm-login-button']").click()
time.sleep(3)
try:
    driver.switch_to.alert.accept()
except:
    print("No alert was observed")
time.sleep(3)
driver.find_element(By.XPATH,"//a[@href='/web/index.php/admin/viewAdminModule']").click()
time.sleep(3)
l=driver.find_elements(By.XPATH,"//div[@class='orangehrm-container']")
time.sleep(7)
l1=[]
for e in l:
    l1.append(e.text)
time.sleep(2)
for e1 in l1:
    if "Admin" in e1:
        print("Admin was found")
        time.sleep(5)
        driver.find_element(By.XPATH,"//p[contains(text(),'Steve')]").click()
        time.sleep(4)
        driver.find_element(By.XPATH,"//a[@href='/web/index.php/auth/logout']").click()
wait=WebDriverWait(driver,5)
t=wait.until(EC.visibility_of_element_located((By.XPATH,"//h5[text()='Login']"))).text
if(t=="Login"):
    print("Logout is done successfully")


