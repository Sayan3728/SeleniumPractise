from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()

driver.get("https://demo.automationtesting.in/Frames.html")
driver.maximize_window()

# SwitchTo Frames Window
# Using Index

#driver.switch_to.frame(0)

# Using name or id

driver.switch_to.frame("singleframe") # id
#driver.switch_to.frame("SingleFrame") # name

# Using web element
#single_frame = driver.find_element(By.XPATH, "//div[@id='Single']/iframe" )
#driver.switch_to.frame(single_frame)

text = driver.find_element(By.TAG_NAME, "input")
time.sleep(4)
text.send_keys("This is text box")
# Return to home default
time.sleep(4)
driver.switch_to.default_content()
time.sleep(4)
