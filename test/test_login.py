from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from dotenv import load_dotenv
import os

load_dotenv()  # loads .env file

def test_valid_login():
    email = os.getenv("ERP_EMAIL")
    password = os.getenv("ERP_PASSWORD")
    url = os.getenv("ERP_URL")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=200)
        page = browser.new_page()

        login = LoginPage(page)
        login.open(url)

        login.login(email, password)
        login.wait_for_successful_login()

        assert page.locator("button:has-text('Log off')").is_visible()

        browser.close()
