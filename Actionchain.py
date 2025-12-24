from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver=webdriver.Chrome()

search = driver.find_element(By.NAME, "q")
search.send_keys("some text")

# Select all and delete using keyboard shortcut
actions = ActionChains(driver)
actions.click(search)
actions.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL)
actions.send_keys(Keys.BACKSPACE)
actions.perform()




#menu and submenu
menu = driver.find_element(By.ID, "menu")
submenu = driver.find_element(By.ID, "submenu")

actions = ActionChains(driver)
actions.move_to_element(menu).click(submenu).perform()


#drag and drop
source = driver.find_element(By.ID, "draggable")
target = driver.find_element(By.ID, "droppable")

actions = ActionChains(driver)
actions.drag_and_drop(source, target).perform()

#Scroll

from selenium.webdriver.common.actions.wheel_input import ScrollOrigin

footer = driver.find_element(By.TAG_NAME, "footer")
scroll_origin = ScrollOrigin.from_element(footer)

actions = ActionChains(driver)
actions.scroll_from_origin(scroll_origin, 0, 300).perform()

