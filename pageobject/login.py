from selenium.webdriver.common.by import By

from pythonsel.pageobject.shop import ShopPage
from pythonsel.utils.browser import BrowserUtil


class LoginPage(BrowserUtil):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.usr = (By.CSS_SELECTOR, '[id="username"]')
        self.psw = (By.CSS_SELECTOR, '[id="password"]')
        self.sub =(By.CSS_SELECTOR,'[id="signInBtn"]')

    def loginn(self,usrnm,pswd):
        self.driver.find_element(*self.usr).send_keys(usrnm)
        self.driver.find_element(*self.psw).send_keys(pswd)
        self.driver.find_element(*self.sub).click()
        shop_pg=ShopPage (self.driver)
        return shop_pg