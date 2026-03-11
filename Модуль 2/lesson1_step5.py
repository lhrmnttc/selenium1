from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

# функция подсчета x
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

# запускаем браузер
driver = webdriver.Chrome()

try:
    # открыть страницу
    driver.get("https://suninjuly.github.io/math.html")

    # считать x
    x_element = driver.find_element(By.ID, "input_value")
    x = x_element.text

    # посчитать функцию
    y = calc(x)

    # ввести ответ
    answer_input = driver.find_element(By.ID, "answer")
    answer_input.send_keys(y)

    # отметить checkbox
    checkbox = driver.find_element(By.ID, "robotCheckbox")
    checkbox.click()

    # radiobutton
    radiobutton = driver.find_element(By.ID, "robotsRule")
    radiobutton.click()

    # нажать Submit
    submit_button = driver.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()

    # чтобы увидеть alert
    time.sleep(5)

finally:
    driver.quit()