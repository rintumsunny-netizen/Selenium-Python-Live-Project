import pytest
from selenium.webdriver.common.by import By

from Constant import Constants
from Pages.LoginPage import LoginPage
from Utilities.ExcelUtility import ExcelUtility


class Test_Login:
    @pytest.mark.run(order=1)
    @pytest.mark.description("Login with Valid Credentials")
    @pytest.mark.smoke
    def test_loginwithvalidcredentials(self,browserinstance):
        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get(Constants.URL)
        excelutility = ExcelUtility(Constants.FILEPATH)
        username= excelutility.get_string_data(2,1,Constants.LOGINPAGE)
        password = excelutility.get_string_data(2,2,Constants.LOGINPAGE)
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password)#chaining of  functions
        homepage = loginpage.click_signIn()


        #TC 1:Valid username and password
        """Username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username1.send_keys(username)

        Password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password1.send_keys(password)

        Signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin"

    @pytest.mark.run(order=2)
    @pytest.mark.description("Login with InValid Username and Valid Password")
    def test_loginwithinvalidUsername(self, browserinstance):
        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        excelutility = ExcelUtility("C:\\Users\\91994\\Downloads\\TestData.xlsx")
        username = excelutility.get_string_data(4, 1, "LoginPage")
        password = excelutility.get_string_data(4, 2, "LoginPage")
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password).click_signIn()  # chaining of  functions


        #TC 2: Invalid Username and ValidPassword
        '''Username2 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username2.send_keys(username)


        Password2 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password2.send_keys(password)

        Signin2 = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin2.click()'''
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"

    @pytest.mark.run(order=3)
    @pytest.mark.description("Login with Valid Username and InValid Password")
    def test_loginwithInvalidPassword(self, browserinstance):
        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        excelutility = ExcelUtility("C:\\Users\\91994\\Downloads\\TestData.xlsx")
        username = excelutility.get_string_data(3, 1, "LoginPage")
        password = excelutility.get_string_data(3, 2, "LoginPage")
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password).click_signIn()

        #TC 3 : Valid Username and Invalid password
        """Username3 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username3.send_keys(username)

        Password3 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password3.send_keys(password)

        Signin3= self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin3.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"

    @pytest.mark.run(order=4)
    @pytest.mark.description("Login with InValid Credentials")
    @pytest.mark.parametrize("username", ["user1","test1","data1"])#to execute multiple test data for same testcases
    def test_loginwithInvalidCredentials(self, browserinstance, username):
        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")
        excelutility = ExcelUtility("C:\\Users\\91994\\Downloads\\TestData.xlsx")
        #username = excelutility.get_string_data(5, 1, "LoginPage")
        password = excelutility.get_string_data(5, 2, "LoginPage")
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password).click_signIn()

        #TC 4 : Invalid username and Invalid Password
        """Username4 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username4.send_keys("username")

        Password4 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password4.send_keys("password")

        Signin4 = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin4.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"














