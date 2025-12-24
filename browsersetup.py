from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.google.com/")

# driver.find_element(By.LINK_TEXT,"Advertising").click()

driver.find_element(By.PARTIAL_LINK_TEXT,"How").click()
