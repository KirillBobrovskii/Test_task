from pages.saby_region_page import SabyRegionPage

def test_saby_region_page(driver):
    saby_region_page = SabyRegionPage(driver)
    saby_region_page.open()
    saby_region_page.contacts_click()
    saby_region_page.more_offices_click()
    saby_region_page.check_region()
    saby_region_page.check_partners()
    saby_region_page.change_region()
