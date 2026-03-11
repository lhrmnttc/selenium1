import math
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

link = "http://suninjuly.github.io/find_link_text"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    link_text = str(math.ceil(math.pow(math.pi, math.e) * 10000))

    browser.find_element(By.LINK_TEXT, link_text).click()

    browser.find_element(By.NAME, "first_name").send_keys("Ivan")
    browser.find_element(By.NAME, "last_name").send_keys("Petrov")
    browser.find_element(By.CLASS_NAME, "form-control.city").send_keys("Smolensk")
    browser.find_element(By.ID, "country").send_keys("Russia")

    browser.find_element(By.CSS_SELECTOR, "body > div > form > button").click()

finally:
    time.sleep(10)
    browser.quit()