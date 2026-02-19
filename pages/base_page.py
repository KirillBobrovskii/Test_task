from selenium.webdriver.chrome.webdriver import WebDriver

class BasePage:
    CONTACTS_LOCATOR = ("xpath", "//li[contains(@class, 'sbisru-Header__menu-item-1')]")
    MORE_OFFICES_LOCATOR = ("xpath", "//div[@id='popup']//a[@class='sbisru-link sbis_ru-link']")

    def __init__(self, driver):
        self.driver:WebDriver = driver
        
    def open(self):
        self.driver.get("https://saby.ru")
        
    def click(self, locator):
        self.driver.find_element(*locator).click()
        
    def find(self, locator):
        return self.driver.find_element(*locator)
    
    def finds(self, locator):
        return self.driver.find_elements(*locator)
        
    def swith_to_page(self, page):
        self.driver.switch_to.window(self.driver.window_handles[page])
