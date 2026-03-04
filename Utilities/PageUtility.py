from selenium.webdriver.support.select import Select


class PageUtility:
    def selectuser(self,selectusertypefield):
        select = Select(selectusertypefield)
        select.select_by_index(1)
