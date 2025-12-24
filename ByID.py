from selenium import webdriver
from selenium.webdriver.common.by import By
# <input id="email" type="text" placeholder="Email id for Sign Up" ng-model="emailid" autofocus="" fdprocessedid="gau7gf">

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Index.html")
email= driver.find_element(By.ID,"email")

email.send_keys("Rocky@gmail.com")
# <img src="enter.png" alt="logo" id="enterimg">
driver.find_element(By.ID,"enterimg").click()