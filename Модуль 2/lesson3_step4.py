import math
from selenium import webdriver
from selenium.webdriver.common.by import By

link = "http://suninjuly.github.io/alert_accept.html"

browser = webdriver.Chrome()
browser.get(link)

# нажимаем кнопку
button = browser.find_element(By.CSS_SELECTOR, "button")
button.click()

# принимаем алерт
confirm = browser.switch_to.alert
confirm.accept()

# решаем капчу
x = browser.find_element(By.ID, "input_value").text
y = str(math.log(abs(12 * math.sin(int(x)))))

browser.find_element(By.ID, "answer").send_keys(y)

# отправляем
browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()