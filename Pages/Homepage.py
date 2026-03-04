from selenium.webdriver.common.by import By



from Utilities.WaitUtility import WaitUtility


class Homepage:
    def __init__(self, driver):
        self.driver = driver
        self.waitUtility = WaitUtility()
        self.adminuserlocator = (By.XPATH,
                                 "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer']")
        self.managenewslocator = (By.XPATH,
                                  "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class = 'small-box-footer']")
        self.adminlocator = (By.XPATH, "//a[@data-toggle='dropdown']")

        self.logoutlocator = (By.XPATH, "//i[@class='ace-icon fa fa-power-off']")

    def click_admin(self):
        adminfield = self.driver.find_element(*self.adminlocator)
        #Admin = self.driver.find_element(By.XPATH, "//a[@data-toggle='dropdown']")
        adminfield.click()
        return self
    def click_logout(self):
        logoutfield = self.driver.find_element(*self.logoutlocator)
        #Logout = self.driver.find_element(By.XPATH, "//i[@class='ace-icon fa fa-power-off']")
        self.waitUtility.wait_until_clickable(logoutfield)
        logoutfield.click()
        from Pages.LoginPage import LoginPage
        return LoginPage(self.driver)
    def click_adminusers(self):
        adminuserfield = self.driver.find_element(*self.adminuserlocator)
        # adminusers = self.driver.find_element(By.XPATH,
        #                                    "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer']")
        adminuserfield.click()
        from Pages.AdminUsers import AdminUsers
        return AdminUsers(self.driver)
    def click_ManageNews(self):
        managenewsfield = self.driver.find_element(*self.managenewslocator)
        #Managenews = self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class = 'small-box-footer']")
        managenewsfield.click()

        from Pages.ManageNews import ManageNews
        return ManageNews(self.driver)
