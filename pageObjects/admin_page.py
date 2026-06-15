from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AdminPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    ADMIN_MENU = (By.XPATH, "//span[text()='Admin']")

    USERNAME_INPUT = (
        By.XPATH,
        "(//input[contains(@class,'oxd-input')])[2]"
    )

    SEARCH_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    def click_admin_menu(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ADMIN_MENU)
        ).click()

    def enter_username(self, username):
        element = self.wait.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        )
        element.clear()
        element.send_keys(username)

    def click_search(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        ).click()

    def is_user_present(self, username):
        try:
            locator = (By.XPATH, f"//div[@role='row']//div[text()='{username}']")
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except:
            return False