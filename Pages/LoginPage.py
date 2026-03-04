from selenium.webdriver.common.by import By


from Utilities.WaitUtility import WaitUtility


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.waitUtility = WaitUtility()
        self.usernamelocator = (By.XPATH, "//input[@placeholder='Username']")
        self.passwordlocator = (By.XPATH, "//input[@placeholder='Password']")
        self.signinlocator = (By.XPATH, "//button[@type='submit']")

    def enter_username(self,username):
        usernamefield =self.driver.find_element(*self.usernamelocator)
        #Username1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        usernamefield.send_keys(username)
        return self
    def enter_password(self,password):
        passwordfield =self.driver.find_element(*self.passwordlocator)
        #Password1 = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        passwordfield.send_keys(password)
        return self

    def click_signIn(self):
        signinfield = self.driver.find_element(*self.signinlocator)
        #Signin = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.waitUtility.wait_until_clickable(self.driver, signinfield)
        signinfield.click()
        from Pages.Homepage import Homepage
        return Homepage(self.driver)
