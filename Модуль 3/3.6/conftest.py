import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_add_option(parser):
    parser.add_option(
        "--language",
        action="store",
        default="en",
        help="Choose language for browser interface"
    )


@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("language")

    options = Options()
    options.add_experimental_option("prefs", {
        "intl.accept_languages": language
    })

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
