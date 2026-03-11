import math
from selenium import webdriver
from selenium.webdriver.common.by import By

link = "http://suninjuly.github.io/redirect_accept.html"

browser = webdriver.Chrome()
browser.get(link)

# нажимаем кнопку
browser.find_element(By.CSS_SELECTOR, "button.trollface").click()

# переключаемся на новую вкладку
new_window = browser.window_handles[1]
browser.switch_to.window(new_window)

# решаем капчу
x = browser.find_element(By.ID, "input_value").text
y = str(math.log(abs(12 * math.sin(int(x)))))

browser.find_element(By.ID, "answer").send_keys(y)
browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()