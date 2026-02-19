from pages.base_page import BasePage

class SabyPage(BasePage):
    TENSOR_LOGO_LOCATOR = ("xpath", "//a[@class='sbisru-Contacts__logo-tensor mb-12']")
    STRENGHT_IS_IN_PEOPLE_BLOCK_LOCATOR = ("xpath", "//p[text()='Сила в людях']")
    MORE_LOCATOR = ("xpath", "//div[@class='tensor_ru-Index__block4-bg']//a")
    WORK_BLOCK_LOCATOR = ("xpath", "//h2[text()='Работаем']")
    IMAGES_LOCATOR = ("xpath", "//div[@class='tensor_ru-About__block3-image-wrapper']/img")
    
    def __init__(self, driver):
        super().__init__(driver)
        
    def contacts_click(self):
        self.click(self.CONTACTS_LOCATOR)
        
    def more_offices_click(self):
        self.click(self.MORE_OFFICES_LOCATOR)
        
    def tensor_logo_click(self):
        self.click(self.TENSOR_LOGO_LOCATOR)
        
    def strenght_is_in_people_block(self):
        self.find(self.STRENGHT_IS_IN_PEOPLE_BLOCK_LOCATOR)
        
    def more_click(self):
        self.click(self.MORE_LOCATOR)
        
    def work_block(self):
        self.find(self.WORK_BLOCK_LOCATOR)
        
    def compare_images(self):
        images = self.finds(self.IMAGES_LOCATOR)
        widths = all(image.get_attribute("width") == images[0].get_attribute("width") for image in images)
        heights = all(image.get_attribute("height") == images[0].get_attribute("height") for image in images)
        assert widths == True
        assert heights == True
