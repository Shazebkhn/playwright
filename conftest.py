import pytest
from playwright.sync_api import sync_playwright

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="append",
        default=["chromium"],
        help="Browsers to run tests against: chromium, firefox, webkit",
    )

@pytest.fixture(scope="session", autouse=True)
def playwright_instance():
    with sync_playwright() as p:
        yield p
#
# @pytest.fixture(params=lambda config: config.getoption("--browser"))
# def browser_type(request, playwright_instance):
#     return getattr(playwright_instance, request.param)
#
# @pytest.fixture
# def browser(browser_type):
#     browser = browser_type.launch(headless=True)
#     yield browser
#     browser.close()

# @pytest.fixture
# def page(browser):
#     context = browser.new_context()
#     page = context.new_page()
#     yield page
#     context.close()


@pytest.fixture
def launch_context(request, playwright_instance):
    browser_name = request.config.getoption("--browser")[0]
    device = request.config.getoption("--device")
    browser_type = getattr(playwright_instance, browser_name)
    browser = browser_type.launch(headless=True)
    if device:
        # from playwright.sync_api import devices
        context = browser.new_context(**playwright_instance.devices[device])
    else:
        context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
    browser.close()

