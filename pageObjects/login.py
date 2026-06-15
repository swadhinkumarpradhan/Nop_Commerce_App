from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilites.readProperties import ReadConfig


class Login_test:

    username_xpath = (By.XPATH, "//input[@name='username']")
    password_xpath = (By.XPATH, "//input[@name='password']")
    login_button_xpath = (By.XPATH, "//button[@type='submit']")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def setusername(self, username):
        user = self.wait.until(EC.visibility_of_element_located(self.username_xpath))
        user.clear()
        user.send_keys(username)

    def setpassword(self, password):
        pwd = self.wait.until(EC.visibility_of_element_located(self.password_xpath))
        pwd.clear()
        pwd.send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button_xpath)).click()