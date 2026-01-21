import pytest
from utils import login
from credentials import valid_user, invalid_users

@pytest.mark.xfail(reason="Demo site has no real login elements")
def test_valid_login(driver):
    driver.get("https://example.com/login")
    login(driver, valid_user["username"], valid_user["password"])

@pytest.mark.xfail(reason="Demo site has no real login elements")
def test_invalid_login(driver):
    driver.get("https://example.com/login")
    for user in invalid_users:
        login(driver, user["username"], user["password"])
