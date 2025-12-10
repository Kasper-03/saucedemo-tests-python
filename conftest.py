import pytest
import datetime
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture()
def driver(request): 

    
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {
    "credentials_enable_service": False,    
    "profile.password_manager_enabled": False, 
    "profile.password_manager_leak_detection": False, 
    "safebrowsing.enabled": True 
    })

    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    driver.maximize_window()
    

    yield driver

    if request.node.rep_call.failed:

        screens_folder = "screenshots"
        if not os.path.exists(screens_folder):
            os.makedirs(screens_folder)
            
        test_name = request.node.name
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        
        file_name = os.path.join(screens_folder, f"ERROR_{test_name}_{timestamp}.png")
        
        driver.save_screenshot(file_name)
        print(f"\n[!!!] Zapisano screenshot w: {file_name}")

    driver.quit()