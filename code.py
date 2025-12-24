from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/")

driver.implicitly_wait(5)

driver.find_element(By.XPATH,"//input[@type='text']").send_keys("sayan12@gmail.com")
driver.find_element(By.XPATH,"//img[@id='enterimg']").click()


wait=WebDriverWait(driver,5)
wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@type='text']"))).send_keys("sayan")


#overidding in Selenium
from selenium import webdriver

class CustomDriver(webdriver.Chrome):

    # overriding get() method of parent Chrome class
    def get(self, url):
        print(f"[LOG] Navigating to: {url}")
        super().get(url)   # call original Chrome.get()


# Using custom driver
driver = CustomDriver()

driver.get("https://google.com")
driver.quit()


#example 2

from selenium.webdriver.remote.webelement import WebElement

class CustomWebElement(WebElement):
    def click(self):
        print(f"[LOG] Auto-logging click on: {self}")
        super().click()

from selenium import webdriver

class CustomChrome(webdriver.Chrome):
    def create_web_element(self, element_id):
        # Override Selenium’s internal WebElement factory
        return CustomWebElement(self, element_id)

driver = CustomChrome()
driver.get("https://example.com")

element = driver.find_element("tag name", "a")
element.click()