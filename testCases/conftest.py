from selenium import webdriver
import pytest

@pytest.fixture()
def setup(browser):
    if browser=='chrome':
        driver=webdriver.Chrome()
        print("lunching chrome")
    elif browser=='edge':
        driver=webdriver.Edge()
        print("edge is lunching")
    else:
        driver=webdriver.Chrome()
    return driver

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")

# pytest html report
def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata["Project Name"] = "NOP_COMMERCE_APP"
        config._metadata["Tester"] = "Your Name"


def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)