import time
from selenium.webdriver.common.by import By


def test_guest_can_add_product_to_basket(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    time.sleep(30)

    add_button = browser.find_element(By.CSS_SELECTOR, "button.btn-add-to-basket")
    assert add_button is not None, "Add to basket button is not found"