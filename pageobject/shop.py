from selenium.webdriver.common.by import By

from pythonsel.pageobject.checkConfirm import CheckConfirm
from pythonsel.utils.browser import BrowserUtil


class ShopPage(BrowserUtil):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.check=(By.XPATH, '//button[contains(text(),"Checkout")]')

    def add_to_cart(self,item):
        self.driver.find_element(By.XPATH,f'//a[text()="{item}"]/parent::h4/parent::div/following-sibling::div/button').click()
        self.driver.find_element(By.CSS_SELECTOR, '[class="nav-link btn btn-primary"]').click()

    def go_to_cart(self):
        self.driver.find_element(*self.check).click()
        ck=CheckConfirm(self.driver)
        return ck

