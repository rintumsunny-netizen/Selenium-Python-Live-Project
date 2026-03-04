from selenium.webdriver.common.by import By


from Utilities.WaitUtility import WaitUtility


class ManageNews:
    def __init__(self, driver):
        self.driver = driver
        self.waitUtility = WaitUtility()
        self.homelocator = (By.XPATH,"//a[text()='Home']")

        self.newlocator = (By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        self.newslocator = (By.XPATH, "//textarea[@id='news']")
        self.savelocator = (By.XPATH, " //button[@type='submit']")
        self.resetlocator = (By.XPATH,"//a[@class='btn btn-rounded btn-warning']")
        self.searchlocator = (By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        self.newstitlelocator = (By.XPATH, "//input[@class='form-control']")

        self.searchbuttonlocator = (By.XPATH, "//button[@class='btn btn-danger btn-fix']")

    def click_home(self):
        homefield = self.driver.find_element(*self.homelocator)
        homefield.click()
        from Pages.Homepage import Homepage
        return Homepage(self.driver)
        #Home = self.driver.find_element(By.XPATH,"//a[text()='Home']")
        #Home.click()

    def click_new(self):
        newfield = self.driver.find_element(*self.newlocator)
        #new =self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        newfield.click()
        return self
    def enter_news(self,text):
        newsfield = self.driver.find_element(*self.newslocator)
        #news = self.driver.find_element(By.XPATH, "//textarea[@id='news']")
        newsfield.send_keys("Hi Selenium")
        return  self
    def click_save(self):
        savefield = self.driver.find_element(*self.savelocator)
        #save=self.driver.find_element(By.XPATH, " //button[@type='submit']")
        savefield.click()
        return self
    def click_reset(self):
        resetfield = self.driver.find_element(*self.resetlocator)
        reset = self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-warning']")
        resetfield.click()
        return self

    def click_search(self):
        searchfield = self.driver.find_element(*self.searchlocator)
       # search =self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        searchfield.click()
        return self
    def enter_newstitle(self,text):
        newstitlefield = self.driver.find_element(*self.newstitlelocator)
        #newstitle = self.driver.find_element(By.XPATH, "//input[@class='form-control']")
        newstitlefield.send_keys("Hi Selenium")
        return self
    def click_searchbutton(self):
        searchbuttonfield = self.driver.find_element(*self.searchbuttonlocator)
        searchbutton = self.driver.find_element(By.XPATH, "//button[@class='btn btn-danger btn-fix']")
        searchbuttonfield.click()
        return self




