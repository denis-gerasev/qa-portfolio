from playwright.sync_api import Page, expect


def test_valid_login(page: Page):
    page.goto("/practice-test-login/")
    page.get_by_label("Username").fill("student")
    page.get_by_label("Password").fill("Password123")
    page.get_by_role("button", name="Submit").click()

    expect(page).to_have_url("/logged-in-successfully/")
    expect(page.get_by_text("Logged In Successfully")).to_be_visible()
    expect(page.get_by_role("link", name="Log out")).to_be_visible()


def test_invalid_password(page: Page):
    page.goto("/practice-test-login/")
    page.get_by_label("Username").fill("student")
    page.get_by_label("Password").fill("Password124")
    page.get_by_role("button", name="Submit").click()

    expect(page).to_have_url("/practice-test-login/")
    error = page.locator("#error")
    expect(error).to_be_visible()
    expect(error).not_to_have_css("opacity", "0")
    expect(error).to_have_text("Your password is invalid!")


def test_both_fields_empty(page: Page):
    page.goto("/practice-test-login/")
    page.get_by_role("button", name="Submit").click()

    expect(page).to_have_url("/practice-test-login/")
    error = page.locator("#error")
    expect(error).to_be_visible()
    expect(error).not_to_have_css("opacity", "0")
    expect(error).to_have_text("Your username is invalid!")


def test_invalid_username(page: Page):
    page.goto("/practice-test-login/")
    page.get_by_label("Username").fill("student1")
    page.get_by_label("Password").fill("Password123")
    page.get_by_role("button", name="Submit").click()

    expect(page).to_have_url("/practice-test-login/")
    error = page.locator("#error")
    expect(error).to_be_visible()
    expect(error).not_to_have_css("opacity", "0")
    expect(error).to_have_text("Your username is invalid!")


def test_successful_logout(page: Page):
    page.goto("/logged-in-successfully/")
    page.get_by_role("link", name="Log out").click()

    expect(page).to_have_url("/practice-test-login/")
    expect(page.get_by_role("button", name="Submit")).to_be_visible()
