import click
import pytest
from selenium.webdriver.common.by import By

from Constant import Constants
from Pages.Homepage import Homepage
from Pages.LoginPage import LoginPage
from Utilities.ExcelUtility import ExcelUtility


class Test_Home:
    @pytest.mark.description("Logout from the application")
    @pytest.mark.flaky(reruns = 2)
    def test_logout(self,crossbrowser):
        self.driver = crossbrowser
        self.driver.maximize_window()
        self.driver.get(Constants.URL)
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password)#chaining of  functions
        homepage = loginpage.click_signIn()
        #homepage = Homepage(self.driver)
        homepage.click_admin()
        loginpage= homepage.click_logout()



        """Username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username1.send_keys("admin")

        Password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password1.send_keys("admin")

        Signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin.click()
        Admin = self.driver.find_element(By.XPATH, "//a[@data-toggle='dropdown']")
        Admin.click()
        Logout = self.driver.find_element(By.XPATH, "//i[@class='ace-icon fa fa-power-off']")
        Logout.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"



