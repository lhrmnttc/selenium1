import math
from selenium import webdriver
from selenium.webdriver.common.by import By

link = "https://SunInJuly.github.io/execute_script.html"

browser = webdriver.Chrome()
browser.get(link)

# читаем значение x
x = browser.find_element(By.ID, "input_value").text
y = str(math.log(abs(12 * math.sin(int(x)))))

# вводим ответ
browser.find_element(By.ID, "answer").send_keys(y)

# скроллим страницу к кнопке
button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
browser.execute_script("arguments[0].scrollIntoView(true);", button)

# отмечаем чекбокс
browser.find_element(By.ID, "robotCheckbox").click()

# выбираем радиокнопку
browser.find_element(By.ID, "robotsRule").click()

# нажимаем кнопку submit
button.click()