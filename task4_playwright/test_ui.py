from playwright.sync_api import sync_playwright


def test_practice_page_elements():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://rahulshettyacademy.com/AutomationPractice/")
        page.check("input[value='radio1']")
        page.check("#checkBoxOption1")
        page.select_option("#dropdown-class-example", "option2")
        page.fill("#autocomplete", "India")
        assert page.is_checked("input[value='radio1']")
        browser.close()
