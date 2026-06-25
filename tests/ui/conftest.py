import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            yield browser
        finally:
            browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    page.goto(BASE_URL, wait_until="domcontentloaded")
    try:
        yield page
    finally:
        context.close()