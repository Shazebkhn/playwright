import pytest
from playwright.sync_api import Playwright, sync_playwright


def test_launchGoogle(playwright: Playwright):
        browser = playwright.chromium.launch(headless=False, slow_mo=1000)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://www.google.com")
        assert "Google" in page.title()

@pytest.mark.smoketest
@pytest.mark.parametrize("browserName",["chromium","firefox"])
def test_newtest(playwright: Playwright, browserName):
    browser = getattr(playwright, browserName).launch(headless=False, slow_mo=2000)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.com")
    assert "Google" in page.title()
    page.pause()
    browser.close()



@pytest.mark.parametrize("device", [
    {"name": "iPhone 13 Pro", "browser": "chromium", "device": "iPhone 13 Pro"},
    {"name": "Chromium Desktop", "browser": "chromium", "device": None},
    {"name": "Samsung Galaxy S8", "browser": "chromium", "device": "Galaxy S8"}
])
def test_google_on_devices(device):
    with sync_playwright() as p:
        browser_type = getattr(p, device["browser"])
        browser = browser_type.launch(headless=False)
        context_args = p.devices[device["device"]] if device["device"] else {}
        context = browser.new_context(**context_args)
        page = context.new_page()
        page.goto("https://www.google.com")
        assert "Google" in page.title()
        browser.close()