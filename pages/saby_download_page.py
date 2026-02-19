import re, os, time
from pages.base_page import BasePage

class SabyDownloadPage(BasePage):
    DOWNLOAD_LOCATOR = ("xpath", "//a[@href='/download']")
    BUTTON_LOCATOR = ("xpath", "(//div[@class='controls-Spoiler__title js-controls-Spoiler__title'])[1]")
    DOWNLOAD_BUTTON_LOCATOR = ("xpath", "//a[@href='https://update.saby.ru/SabyDesktopLite/master/min/win32/sabylite-setup.msi']")
    
    def __init__(self, driver):
        super().__init__(driver)
        
    def download_click(self):
        self.click(self.DOWNLOAD_LOCATOR)
        
    def button_click(self):
        self.click(self.BUTTON_LOCATOR)
        
    def download_button_click(self):
        if os.path.exists(os.getcwd() + f"\\downloads\\sabylite-setup.msi"):
            os.remove(os.getcwd() + f"\\downloads\\sabylite-setup.msi")
        self.click(self.DOWNLOAD_BUTTON_LOCATOR)
        while not os.path.exists(os.getcwd() + f"\\downloads\\sabylite-setup.msi"):
            time.sleep(1)
        
    def check_file_size(self):
        text = self.find(self.DOWNLOAD_BUTTON_LOCATOR).text
        size = float(re.findall(r'\d+\.\d+|\d+', text)[0])
        file_size = round(os.path.getsize(os.getcwd() + f"\\downloads\\sabylite-setup.msi") / (1024 * 1024), 2)
        assert size == file_size
