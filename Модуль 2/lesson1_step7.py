from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


driver = webdriver.Chrome()

try:
    driver.get("http://suninjuly.github.io/get_attribute.html")

    # найти сундук и взять оттуда valuex
    chest = driver.find_element(By.ID, "treasure")
    x = chest.get_attribute("valuex")

    y = calc(x)

    # ввести ответ
    answer_input = driver.find_element(By.ID, "answer")
    answer_input.send_keys(y)

    # отметить чекбокс
    checkbox = driver.find_element(By.ID, "robotCheckbox")
    checkbox.click()

    # кликнуть на радиокнопку
    radiobutton = driver.find_element(By.ID, "robotsRule")
    radiobutton.click()

    submit_button = driver.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()

    time.sleep(5)

finally:
    driver.quit()