import pytest
from selenium.webdriver.common.by import By

@pytest.mark.xfail(reason="Forgot password link not available on demo site")
def test_forgot_password(driver):
    driver.get("https://example.com/login")
    driver.find_element(By.LINK_TEXT, "Forgot Password").click()
