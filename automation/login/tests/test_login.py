from playwright.sync_api import Page, expect


def test_valid_login(page: Page):
    page.goto("practice-test-login/")
    page.get_by_label("Username").fill("student")
    page.get_by_label("Password").fill("Password123")
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_role("link", name="Log out")).to_be_visible()


def test_invalid_password(page: Page):
    page.goto("practice-test-login/")
    page.get_by_label("Username").fill("student")
    page.get_by_label("Password").fill("Password124")
    page.get_by_role("button", name="Submit").click()
    expect(page.locator("#error")).to_be_visible()
    #expect(page.get_by_text("Your password is invalid!")).to_be_visible()
    # ^^^ doesn't work because the page has the same text in the example test case 3

def test_both_fields_empty(page: Page):
    page.goto("practice-test-login/")
    page.get_by_role("button", name="Submit").click()
    expect(page.locator("#error")).to_be_visible()

def test_invalid_username(page: Page):
    page.goto("practice-test-login/")
    page.get_by_label("Username").fill("student1")
    page.get_by_label("Password").fill("Password123")
    page.get_by_role("button", name="Submit").click()
    expect(page.locator("#error")).to_be_visible()

def test_successful_logout(page: Page):
    page.goto("practice-test-login/logged-in-successfully/")
    page.get_by_role("link", name="Log out").click()
    expect(page.get_by_role("button", name="Submit")).to_be_visible()
