from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://www.webdriveruniversity.com/Dropdown-Checkboxes-RadioButtons/index.html")
driver.maximize_window()

sel_web=driver.find_element(By.XPATH,"//select[@class='dropdown-menu-lists']")
sel=Select(sel_web)
print("Selecting Python")
time.sleep(3)
sel.select_by_index(2)
time.sleep(5)
sel_web.is_selected()
sel_web1=driver.find_element(By.ID,"dropdowm-menu-2")
sel1=Select(sel_web1)
time.sleep(3)
print("Selecting Framework")
sel_web1.is_selected()
sel1.select_by_value("testng")
time.sleep(5)
sel_web3=driver.find_element(By.ID,"dropdowm-menu-3")
sel3=Select(sel_web3)
time.sleep(3)
print("Selecting Frontend")
sel3.select_by_visible_text("HTML")
sel_web3.is_selected()
time.sleep(5)


"""
| Element  | Verification Method          |
| -------- | ---------------------------- |
| Dropdown | `first_selected_option.text` |
| Checkbox | `is_selected()`              |
| Radio    | `is_selected()`              |
| Button   | `is_enabled()`               |
| Element  | `is_displayed()`             |

"""