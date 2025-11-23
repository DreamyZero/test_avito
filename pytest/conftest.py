import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def base_url():
    return "https://avito-tech-internship-psi.vercel.app/issues" 
@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        yield browser
        browser.close()
        
@pytest.fixture
def page(browser, base_url):
    page = browser.new_page()
    # Авторизация
    page.goto(f"{base_url}/login")
    page.fill("#username", "admin")
    page.fill("#password", "admin123")
    page.click("button[type='submit']")
    page.wait_for_url(f"{base_url}/projects")
    return page