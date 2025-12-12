from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pythonsel.utils.browser import BrowserUtil


class CheckConfirm(BrowserUtil):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    def check(self,cou):
        self.driver.find_element(By.ID, "country").send_keys(cou)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, cou))).click()
        self.driver.find_element(By.CSS_SELECTOR, '[for="checkbox2"]').click()

    def confirm(self):
        self.driver.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
        conf = self.driver.find_element(By.XPATH, "//strong[contains(text(),'Success!')]").text
        assert 'Success' in conf
        print(conf)

