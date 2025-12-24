from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")

#//tag[@attribute="value"]
    # First_name=driver.find_element(By.XPATH,"//input[@placeholder='First Name']")
    # First_name.send_keys("Sayan")
    # time.sleep(7)

#//*[@attribute="value"]
First_name = driver.find_element(By.XPATH, "//*[@placeholder='First Name']")
First_name.send_keys("Sayan")
time.sleep(7)

#text
First_name_text = driver.find_element(By.XPATH, "//label[text()='Full Name* ']").text
print(First_name_text)

#contains
# //tag[contains(@attribute,"Partial value")]
# Last_name=driver.find_element(By.XPATH,"//input[contains(@placeholder, 'Last')]")
# Last_name.send_keys("Bhattacharya")
# time.sleep(7)

#AND and OR

# '//tag[@attribute1="value1" and @attribute2 ="value2"]' --->both need to be passed
# '//tag[@attribute1="value1" or @attribute2 ="value2"]'----->either one is enough

# //input[@type='text' and @placeholder='Last Name']
# //input[@placeholder='Last Name' or @placeholder='First Name']
# //input[contains(@placeholder, 'Name') and contains(@class, 'form-control')]
#//input[contains(@placeholder, 'Last') or contains(@placeholder, 'First')]


#CHILD-PARENT-Ancestor

# //form[@id='basicBootstrapForm']/child::div
#//form[@id='basicBootstrapForm']/parent::div
# //form[@id='basicBootstrapForm']/ancestor::div

#following-sibling-preceding
# <input type="checkbox" id="checkbox1" value="Cricket">
# <label class="checks" style="text-align: right"> Cricket </label>
#
# Get the <label> from <input> using following-sibling
# xpath
# //input[@id='checkbox1']/following-sibling::label
#
# Get the <input> from <label> using preceding-sibling
# xpath
# //label[contains(text(), 'Cricket')]/preceding-sibling::input
