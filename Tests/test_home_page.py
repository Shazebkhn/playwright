import pytest
from pages.home_page import HomePage

@pytest.mark.parametrize("url", ["https://example.com"])
def test_home_page_header(launch_context, url):
    home = HomePage(launch_context)
    home.goto(url)
    assert "Example Domain" in home.get_header_text()

