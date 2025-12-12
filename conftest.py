import os
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )

@pytest.fixture(scope="function")
def browserIns(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    chrome = webdriver.ChromeOptions()
    edge = webdriver.EdgeOptions()

    # -- Chrome
    if browser_name == "chrome":
        chrome.add_argument("--ignore-certificate-errors")
        driver = webdriver.Chrome(options=chrome)
    elif browser_name == "edge":
        edge.add_argument("--ignore-certificate-errors")
        driver = webdriver.Edge(options=edge)
    driver.implicitly_wait(2)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    yield driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join(os.path.dirname(__file__), 'report')
            file_name = os.path.join(reports_dir, report.nodeid.replace("::", "_") + ".png")
            print("file name is " + file_name)
            _capture_screenshot(file_name)
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))
        report.extras = extra


def _capture_screenshot(file_name):
    return driver.get_screenshot_as_file(file_name)
