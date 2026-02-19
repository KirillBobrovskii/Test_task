from pages.saby_page import SabyPage

def test_saby_page(driver):
    saby_page = SabyPage(driver)
    saby_page.open()
    saby_page.contacts_click()
    saby_page.more_offices_click()
    saby_page.tensor_logo_click()
    saby_page.swith_to_page(1)
    saby_page.strenght_is_in_people_block()
    saby_page.more_click()
    saby_page.work_block()
    saby_page.compare_images()
