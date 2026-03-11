import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestRegistration(unittest.TestCase):

    def test_registration1_success(self):
        link = "http://suninjuly.github.io/registration1.html"
        browser = webdriver.Chrome()
        try:
            browser.get(link)

            # уникальные селекторы для обязательных полей
            browser.find_element(By.CSS_SELECTOR, ".first_block .first_class input").send_keys("Имя")
            browser.find_element(By.CSS_SELECTOR, ".first_block .second_class input").send_keys("Фамилия")
            browser.find_element(By.CSS_SELECTOR, ".first_block .third_class input").send_keys("ttt@example.com")

            browser.find_element(By.CSS_SELECTOR, "button.btn").click()

            # проверка результата
            welcome_text = browser.find_element(By.TAG_NAME, "h1").text
            self.assertEqual(
                welcome_text,
                "Congratulations! You have successfully registered!",
                "Текст поздравления не совпал"
            )
        finally:
            browser.quit()

    def test_registration2_should_fail(self):
        link = "http://suninjuly.github.io/registration2.html"
        browser = webdriver.Chrome()
        try:
            browser.get(link)

            # селекторы на registration2.html один из них не находится -> NoSuchElementException
            browser.find_element(By.CSS_SELECTOR, ".first_block .first_class input").send_keys("Имя")
            browser.find_element(By.CSS_SELECTOR, ".first_block .second_class input").send_keys("Фамилия")
            browser.find_element(By.CSS_SELECTOR, ".first_block .third_class input").send_keys("ttt@example.com")

            browser.find_element(By.CSS_SELECTOR, "button.btn").click()

            # если вдруг дойдет сюда (но не должно), проверим текст
            welcome_text = browser.find_element(By.TAG_NAME, "h1").text
            self.assertEqual(
                welcome_text,
                "Congratulations! You have successfully registered!",
                "Текст поздравления не совпал"
            )
        finally:
            browser.quit()


if __name__ == "__main__":
    unittest.main()