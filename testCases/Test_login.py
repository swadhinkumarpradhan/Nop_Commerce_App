from selenium import webdriver
import pytest
from pageObjects.login import Login_test
from utilites.readProperties import ReadConfig
from utilites.customLogger import LogGen

class Test_001:

    Base_url = ReadConfig.getApplicationURl()
    username = ReadConfig.useremail()
    password = ReadConfig.USerpass()
    logger=LogGen.loggen()
    
    @pytest.mark.sanity
    @pytest.mark.regression
    def test_homepage_title(self,setup):
        self.logger.info("****** Test_001_Login ****")
        self.logger.info("****** started homg page title*******")
        self.driver=setup
        self.driver.get(self.Base_url)
        act_title=self.driver.title
        
        if act_title=="OrangeHRM":
            assert True
            self.driver.close()
            self.logger.info("******Pass*******")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_homepagetitle.png")
            self.driver.close()
            self.logger.error("****** Test fail*******")
            assert False

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_login(self,setup):
        self.logger.info("****** Login test started*******")
        self.driver=setup
        self.driver.get(self.Base_url)
        self.lp=Login_test(self.driver)
        self.lp.setusername(self.username)
        self.lp.setpassword(self.password)
        self.lp.click_login()
        title=self.driver.title
        if title=="OrangeHRM":
            assert True
            self.logger.info("****** login pass*******")
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_homepagetitle1.png")
            self.driver.close()
            self.logger.error("******login fail*******")
            assert False
        
  