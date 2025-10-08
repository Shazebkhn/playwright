import pytest
from playwright.sync_api import Playwright



@pytest.fixture(scope="function")
def getPage(playwright: Playwright):
    print("Launching Browser")
    browser = playwright.chromium.launch(headless=False) #, slow_mo=2000)
    context = browser.new_context()
    page = context.new_page()
    return page

@pytest.fixture(scope= "session")
def credentials(request):
    return request.param


