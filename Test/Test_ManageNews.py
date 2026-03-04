import pytest
from selenium.webdriver.common.by import By

from Constant import Constants
from Pages.LoginPage import LoginPage
from Pages.ManageNews import ManageNews
from Utilities.ExcelUtility import ExcelUtility


class Test_ManageNews:
    @pytest.mark.description("To navigate to homepage from admin from Manage News page")
    def test_managenews(self,browserinstance):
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
        #manageNews = ManageNews(self.driver)
        manageNews = homepage.click_ManageNews()
        #managenews = ManageNews(self.driver)
        manageNews.click_home()





        """Username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username1.send_keys(username)

        Password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password1.send_keys(password)

        Signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin.click()
        Managenews = self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class = 'small-box-footer']")
        Managenews.click()
        Home = self.driver.find_element(By.XPATH,"//a[text()='Home']")
        Home.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/home"

        #TC for entering the news by clicking on new button in manage news

    @pytest.mark.description("Add news page")
    def test_addnews(self,browserinstance):

        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")

        excelutility = ExcelUtility("C:\\Users\\91994\\Downloads\\TestData.xlsx")
        username = excelutility.get_string_data(2, 1, "LoginPage")
        password = excelutility.get_string_data(2, 2, "LoginPage")
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password)#chaining of  functions
        homepage = loginpage.click_signIn()
        #loginpage.click_signIn()
        #manageNews = ManageNews(self.driver)
        manageNews = homepage.click_ManageNews()
        #manageNews = ManageNews(self.driver)
        manageNews.click_new().enter_news("Hi Selenium").click_save()


        """Username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        Username1.send_keys(username)

        Password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        Password1.send_keys(password)

        Signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        Signin.click()
        Managenews = self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class = 'small-box-footer']")
        Managenews.click()
        new =self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        new.click()
        news = self.driver.find_element(By.XPATH, "//textarea[@id='news']")
        news.send_keys("Hi Selenium")
        save=self.driver.find_element(By.XPATH, " //button[@type='submit']")
        save.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/News/add"

    @pytest.mark.description("Reset the News page")
    def test_reset(self, browserinstance):

        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")

        excelutility = ExcelUtility("C:\\Users\\91994\\Downloads\\TestData.xlsx")
        username = excelutility.get_string_data(2, 1, "LoginPage")
        password = excelutility.get_string_data(2, 2, "LoginPage")
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password)#chaining of  functions
        homepage = loginpage.click_signIn()
        #loginpage.click_signIn()
        #manageNews = ManageNews(self.driver)
        manageNews = homepage.click_ManageNews()
        #manageNews = ManageNews(self.driver)
        manageNews.click_reset()


        """username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        username1.send_keys(username)

        password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password1.send_keys(password)

        signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        signin.click()
        managenews = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class = 'small-box-footer']")
        managenews.click()
        reset = self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-warning']")
        reset.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/list-news"

    @pytest.mark.description("Search the News")
    def test_search(self,browserinstance):
        self.driver = browserinstance
        self.driver.maximize_window()
        self.driver.get("https://groceryapp.uniqassosiates.com/admin/login")

        excelutility = ExcelUtility("C:\\Users\\91994\\Downloads\\TestData.xlsx")
        username = excelutility.get_string_data(2, 1, "LoginPage")
        password = excelutility.get_string_data(2, 2, "LoginPage")
        loginpage = LoginPage(self.driver)
        loginpage.enter_username(username).enter_password(password)#chaining of  functions
        homepage = loginpage.click_signIn()
        #manageNews = ManageNews(self.driver)
        manageNews = homepage.click_ManageNews()
        manageNews.click_search().enter_newstitle("Hi Selenium").click_searchbutton()
        #manageNews.enter_newstitle("Hi Selenium")
        #manageNews.click_searchbutton()

        """username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        username1.send_keys(username)

        password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password1.send_keys(password)

        signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        signin.click()
        managenews = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class = 'small-box-footer']")
        managenews.click()
        search =self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        search.click()
        newstitle = self.driver.find_element(By.XPATH,"//input[@class='form-control']")
        newstitle.send_keys("Hi Selenium")
        searchbutton = self.driver.find_element(By.XPATH, "//button[@class='btn btn-danger btn-fix']")
        searchbutton.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/news/index"




