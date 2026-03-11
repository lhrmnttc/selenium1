import time
import pytest

from pages.product_page import ProductPage
from pages.login_page import LoginPage


link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        registration_link = "http://selenium1py.pythonanywhere.com/accounts/login/"
        page = LoginPage(browser, registration_link)
        page.open()

        email = str(time.time()) + "@fakemail.org"
        password = "Qwerty123456"

        page.register_new_user(email, password)
        page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        page = ProductPage(browser, link)
        page.open()
        page.should_not_be_success_message()

    def test_user_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, link)
        page.open()
        page.add_to_basket()

        page.should_be_success_message()
        page.should_be_basket_info_message()
        page.should_be_added_product_name()
        page.should_be_correct_basket_price()