import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture()
def driver():
    options = Options()
    options.add_experimental_option("prefs", {
        "download.default_directory": f"{os.path.dirname(__file__)}\\downloads", 
        "safebrowsing.enabled": True, 
    })
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    return driver
