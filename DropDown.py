from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")


select_web=driver.find_element(By.ID,"Skills")

sel=Select(select_web)

#index
sel.select_by_index(5)

#value
sel.select_by_value("Art Design")

#visible_text
sel.select_by_visible_text("AutoCAD")
time.sleep(5)

#navigate to another url
driver.get("https://www.google.com/")

print(driver.current_url)
#back
driver.back()
#refresh
driver.refresh()
#forward
driver.forward()

"""

| Element  | Verification Method          |
| -------- | ---------------------------- |
| Dropdown | `first_selected_option.text` |
| Checkbox | `is_selected()`              |
| Radio    | `is_selected()`              |
| Button   | `is_enabled()`               |
| Element  | `is_displayed()`             |

"""