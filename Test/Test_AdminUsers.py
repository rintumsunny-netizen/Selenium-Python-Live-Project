import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Constant import Constants
from Pages.AdminUsers import AdminUsers
from Pages.LoginPage import LoginPage
from Utilities.ExcelUtility import ExcelUtility





class Test_AdminUsers:
    @pytest.mark.description("Add Admin Users")
    def test_adminusers(self,browserinstance):
        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get(Constants.URL)
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password)#chaining of  functions
        homepage = loginpage.click_signIn()
        #loginpage.click_signIn()
        #adminusers = AdminUsers(self.driver)
        #homepage = adminusers.click_adminusers()
        adminusers = homepage.click_adminusers()
        adminusers.click_newadminbutton().enter_usernameadmin(username).enter_passwordadmin(password).select_usertype().save_admin()
        #adminusers.enter_passwordadmin(password)
        #adminusers.select_usertype()
        #adminusers.save_admin()

        """Username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username1.send_keys(username)

        Password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password1.send_keys(password)

        Signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin.click()

        adminusers = self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer']")
        adminusers.click()
        newadminbutton = self.driver.find_element(By.XPATH, "//a[@class ='btn btn-rounded btn-danger']")
        newadminbutton.click()
        usernameadmin = self.driver.find_element(By.XPATH, "//input[@id='username']")
        usernameadmin.send_keys(username)
        passwordadmin = self.driver.find_element(By.XPATH, "//input[@id='password']")
        passwordadmin.send_keys(password)
        selectusertype = self.driver.find_element(By.XPATH, "//select[@id='user_type']")
        select = Select(selectusertype)
        select.select_by_index(1)
        saveadmin = self.driver.find_element(By.XPATH, "//button[@name='Create']")
        saveadmin.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/user/add"







