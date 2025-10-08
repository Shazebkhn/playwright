import json
import os

import pytest

from PageObjects.dashboard import DashboardPage
from PageObjects.login import LoginPage
from generic.conftest import getPage


with open('../data/users.json') as f:
    users = json.load(f)
    print(users)

@pytest.mark.parametrize("user", users)
def test_searchJob(getPage, user):
    print(user)
    username = user["username"]
    password = user["password"]
    login = LoginPage(getPage)
    login.navigate()
    login.login(username, password)
    dashboard = DashboardPage(getPage)
    dashboard.searchText()
    dashboard.selectJob()
