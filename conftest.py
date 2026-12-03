import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    
    driver.implicitly_wait(10)


    yield driver

    driver.quit()    
    
@pytest.fixture
def base_url():
    return "https://reqres.in/api"

@pytest.fixture
def headers():
    return { "x-api-key": "pub_e206605de3fe2e6a635aa92d69a7d45ac78e75dba2acd2fa932d3645fa2e6cf7"}

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    report = outcome.get_result()