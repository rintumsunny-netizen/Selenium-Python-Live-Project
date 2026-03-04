from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Utilities.PageUtility import PageUtility
from Utilities.WaitUtility import WaitUtility


class AdminUsers:
    def __init__(self, driver):
        self.driver = driver
        self.waitUtility = WaitUtility()
        self.pageutility = PageUtility()
        self.newadminlocator = (By.XPATH, "//a[@class ='btn btn-rounded btn-danger']")
        self.usernameadminlocator = (By.XPATH, "//input[@id='username']")
        self.passwordadminlocator = (By.XPATH, "//input[@id='password']")
        self.selectusertypelocator = (By.XPATH, "//select[@id='user_type']")
        self.saveadminlocator = (By.XPATH, "//button[@name='Create']")

    def click_newadminbutton(self) :
        newadminusefield = self.driver.find_element(*self.newadminlocator)
        #newadminbutton = self.driver.find_element(By.XPATH, "//a[@class ='btn btn-rounded btn-danger']")
        newadminusefield.click()
        return self
    def enter_usernameadmin(self,username):
        usernameadminfield = self.driver.find_element(*self.usernameadminlocator)
        #usernameadmin = self.driver.find_element(By.XPATH, "//input[@id='username']")
        usernameadminfield.send_keys(username)
        return self
    def enter_passwordadmin(self,password):
        passwordadminfield = self.driver.find_element(*self.passwordadminlocator)
        #passwordadmin = self.driver.find_element(By.XPATH, "//input[@id='password']")
        passwordadminfield.send_keys(password)
        return self
    def select_usertype(self):
        selectusertypefield = self.driver.find_element(*self.selectusertypelocator)
        #selectusertype = self.driver.find_element(By.XPATH, "//select[@id='user_type']")
        #select = Select(selectusertypefield)
        #select.select_by_index(1)
        self.pageutility.selectuser(selectusertypefield)
        return self
    def save_admin(self):
        saveadminfield = self.driver.find_element(*self.saveadminlocator)
        #saveadmin = self.driver.find_element(By.XPATH, "//button[@name='Create']")
        saveadminfield.click()
        return self