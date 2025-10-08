import pytest


class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto("https://in.linkedin.com/")

    def login(self, Email, Password):
        self.page.get_by_role("link", name="Sign in", exact=True).click()
        self.page.get_by_role("textbox", name="Email or Phone").fill(Email)
        self.page.get_by_role("textbox", name="Password").fill(Password)
        self.page.locator("button[type='submit']").click()