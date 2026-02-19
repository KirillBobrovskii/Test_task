import time
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SabyRegionPage(BasePage):
    REGION_LOCATOR = ("xpath", "(//div[@id='container']//span/span)[1]")
    PARTNER_LOCATOR = ("xpath", "(//div[@name='itemsContainer'])[1]")
    PARTNER_LIST_LOCATOR = ("xpath", "//div[@id='city-id-2']")
    KAMCHATKA_LOCATOR = ("xpath", "//span[@title='Камчатский край']")

    def __init__(self, driver):
        super().__init__(driver)
        
    def contacts_click(self):
        self.click(self.CONTACTS_LOCATOR)
        
    def more_offices_click(self):
        self.click(self.MORE_OFFICES_LOCATOR)
        
    def check_region(self):
        assert self.find(self.REGION_LOCATOR).text == "Ярославская обл."
        
    def check_partners(self):
        self.find(self.PARTNER_LOCATOR)
        
    def change_region(self):
        self.click(self.REGION_LOCATOR)
        self.click(self.KAMCHATKA_LOCATOR)
        assert WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(self.REGION_LOCATOR, "Камчатский край"))
        assert WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(self.PARTNER_LIST_LOCATOR, "Петропавловск-Камчатский"))
        assert self.driver.title == "Saby Контакты — Камчатский край"
        assert self.driver.current_url == "https://saby.ru/contacts/41-kamchatskij-kraj?tab=clients"
