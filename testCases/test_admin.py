from selenium import webdriver
import pytest
from pageObjects.login import Login_test
from utilites.readProperties import ReadConfig
from utilites.customLogger import LogGen
from pageObjects.admin_page import AdminPage

class Test_Admin:

    Base_url = ReadConfig.getApplicationURl()
    username = ReadConfig.useremail()
    password = ReadConfig.USerpass()
    logger=LogGen.loggen()

   
    @pytest.mark.regression
    def test_search_admin_user(self, setup):

        self.driver = setup
        self.logger.info("Starting Admin Search Test")

        self.driver.get(self.Base_url)

        self.lp=Login_test(self.driver)
        self.lp.setusername(self.username)
        self.lp.setpassword(self.password)
        self.lp.click_login()


        # Admin Page
        self.ap = AdminPage(self.driver)
        self.ap.click_admin_menu()

        # SEARCH USER
        self.ap.enter_username("Admin")
        self.ap.click_search()

        # WAIT + VALIDATION (IMPORTANT)
        assert self.ap.is_user_present("Admin")

        self.logger.info("===== Test Passed =====")
        self.driver.close()