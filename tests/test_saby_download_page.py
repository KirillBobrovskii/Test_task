import time
from pages.saby_download_page import SabyDownloadPage

def test_saby_download_page(driver):
    saby_downdload_page = SabyDownloadPage(driver)
    saby_downdload_page.open()
    saby_downdload_page.download_click()
    saby_downdload_page.button_click()
    saby_downdload_page.download_button_click()
    saby_downdload_page.check_file_size()
