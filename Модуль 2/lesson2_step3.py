from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

link = "https://suninjuly.github.io/selects1.html"

browser = webdriver.Chrome()
browser.get(link)

# считываем числа
num1 = browser.find_element(By.ID, "num1").text
num2 = browser.find_element(By.ID, "num2").text

# считаем сумму
result = str(int(num1) + int(num2))

# выбираем значение из списка
select = Select(browser.find_element(By.TAG_NAME, "select"))
select.select_by_value(result)

# нажимаем кнопку
browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()