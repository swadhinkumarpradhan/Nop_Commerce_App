from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.mark.parametrize("username,password", [
    ("Admin", "admin123"),
    ("Admin", "wrong123"),
    ("wronguser", "admin123")
])



@pytest.mark.regression
def test_login(setup, username, password):

    driver = setup
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    wait = WebDriverWait(driver, 10)

    # WAIT for username field
    user = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    user.clear()
    user.send_keys(username)

    # WAIT for password field
    pwd = wait.until(EC.presence_of_element_located((By.NAME, "password")))
    pwd.clear()
    pwd.send_keys(password)

    # WAIT for login button
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))).click()